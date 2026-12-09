"""Codex-Lab 업무 기록 발급 및 읽기 전용 무결성 검사 (Windows, Python 3.13, PyYAML)."""
import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from contextlib import contextmanager
from datetime import date, datetime
from pathlib import Path
from urllib.parse import unquote

import msvcrt
import yaml

ROOT = Path(__file__).resolve().parents[2]
SYS = "80 - System"
STATE = SYS + "/Issuance"
PROJECTS = "30 - Projects"
PID = r"PRJ-(?!0000)\d{4}"
RID = rf"(?:PER|COR|SHR|{PID})-[A-Z]{{3}}-(?!0000)\d{{4}}"
DATES = {"created", "updated", "due", "data_date", "report_date"}
LISTS = {"tags", "related", "related_project_ids", "modules"}
TEXT = set("owner source source_activity_id source_wbs_id source_document_no project_name project_type record_kind".split())
SYSTEM_KEYS = {"id", "type", "scope", "environment", "project_id", "record_kind", "created"}
OPTIONAL = (TEXT | DATES | LISTS | {"status", "priority"}) - SYSTEM_KEYS - {"modules","project_name","project_type"}
WIKI = re.compile(r"!?\[\[([^\]\n]+)\]\]")
HEADER = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", re.S)
FENCE = re.compile(r"(?ms)^[ \t]*\x60{3,}[^\n]*\n.*?^[ \t]*\x60{3,}[ \t]*$|(?ms:^[ \t]*~{3,}[^\n]*\n.*?^[ \t]*~{3,}[ \t]*$)")
LOCAL_LINK = re.compile(r"!?\[[^\]\n]*\]\((<[^>]+>|[^)\n]+)\)")
RULES = None


def require(condition, message):
    if not condition:
        raise ValueError(message)


class UniqueLoader(yaml.SafeLoader):
    """중복 YAML 키로 앞선 값이 사라지는 입력을 거부한다."""


def mapping(loader, node):
    keys = [loader.construct_object(key) for key, _ in node.value]
    require(len(keys) == len(set(keys)), "중복 YAML 키")
    return yaml.SafeLoader.construct_mapping(loader, node)


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)


def safe(rel):
    path = Path(rel)
    require(not path.is_absolute() and not path.drive and ".." not in path.parts, f"허용 경로 이탈: {rel}")
    target = ROOT / path
    for item in (target, *target.parents):
        if item == ROOT:
            break
        require(not item.is_symlink() and not item.is_junction(), f"링크/Junction 경로: {item.name}")
    require(target.resolve().is_relative_to(ROOT), f"실제 경로 이탈: {rel}")
    return target


def read(p):
    return p.read_text(encoding="utf-8-sig")


def sha(value):
    return hashlib.sha256(value).hexdigest()


def json_bytes(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def parse(text):
    match = HEADER.match(text)
    if not match:
        require(not text.startswith("---\n"), "YAML 헤더 미종료")
        return {}, text
    props = yaml.load(match[1], Loader=UniqueLoader)
    require(isinstance(props, dict), "Properties는 매핑이어야 함")
    return props, text[match.end():]


def win_name(token):
    require(isinstance(token, str) and 0 < len(token) <= 150 and token == token.strip()
            and not re.search(r'[<>:"/\\|?*\x00-\x1f\[\]#^]', token)
            and not token.endswith(".") and not re.fullmatch(r"(CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:\..*)?", token, re.I),
            f"잘못된 Windows/Obsidian 파일명: {token!r}")
    return token


def folder(scope, kind, pid=None):
    if scope == "project":
        require(isinstance(pid, str) and re.fullmatch(PID, pid), "유효한 프로젝트 ID 필요")
        return f"{PROJECTS}/{pid}/Records"
    require(pid is None, "project_id는 프로젝트 소유 기록에만 허용")
    require(scope in {"personal","corporate","shared"}, "미정의 scope")
    return {"personal":"10 - Personal/Records","corporate":"20 - Corporate/Records",
            "shared":"50 - Resources" if kind == "reference" else "40 - Knowledge"}[scope]


def project(pid, env):
    require(isinstance(pid, str) and re.fullmatch(PID, pid), f"잘못된 프로젝트 ID: {pid}")
    p = safe(f"{PROJECTS}/{pid}/{pid} - Project.md")
    require(p.is_file(), f"존재하지 않는 프로젝트: {pid}")
    props, _ = parse(read(p))
    require((props.get("id"),props.get("project_id"),props.get("type"),props.get("environment"),props.get("scope"))
            == (pid,pid,"project",env,"project"), f"프로젝트 원천/환경 불일치: {pid}")


def templates():
    catalog = {}
    for p in safe(SYS+"/Templates").glob("* Template.md"):
        props, body = parse(read(safe(p.relative_to(ROOT))))
        if not props:
            continue
        catalog[p.stem.removesuffix(" Template")] = (props, body)
    return catalog


def validate(a, rel, catalog, archived=False):
    for k in ("id","type","scope","environment","created"):
        require(k in a and a[k] not in (None,""), f"필수 속성 누락: {k}")
    kind, ident, scope, env = (a[k] for k in ("type","id","scope","environment"))
    require(kind in RULES["prefixes"] and scope in RULES["scopes"] and env in RULES["environments"], "type/scope/environment 오류")
    for k in TEXT | SYSTEM_KEYS - {"created"} | {"status"}:
        if k in a:
            require(isinstance(a[k], str) and a[k].strip(), f"텍스트 필요: {k}")
    for k in DATES & a.keys():
        d = a[k]
        require(type(d) is date or (type(d) is str and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) and date.fromisoformat(d)), f"날짜 오류: {k}")
    for k in LISTS & a.keys():
        require(type(a[k]) is list and all(type(x) is str and x.strip() for x in a[k]), f"문자열 목록 필요: {k}")
    if "priority" in a:
        require(type(a["priority"]) is int and 1 <= a["priority"] <= 5, "priority는 정수 1~5")
    states = RULES["status"].get(kind)
    if states:
        require(any(a.get("status") in group for group in states), "미정의/누락 status")
    else:
        require("status" not in a, "상태 비대상 유형")
    pid = a.get("project_id")
    if kind == "project":
        require(scope=="project" and ident==pid and re.fullmatch(PID,ident), "프로젝트 소유/ID 오류")
        require(a.get("project_name") and a.get("project_type") in RULES["projectTypes"], "프로젝트 필수 속성 오류")
        require(all(m in RULES["modules"] for m in a.get("modules", [])), "미정의 모듈")
        require(archived or rel == f"{PROJECTS}/{pid}/{pid} - Project.md", "프로젝트 대표 경로 오류")
    else:
        dest = folder(scope, kind, pid)
        owner = pid if scope=="project" else {"personal":"PER","corporate":"COR","shared":"SHR"}[scope]
        require(re.fullmatch(RID, ident) and ident.startswith(owner+"-"+RULES["prefixes"][kind]+"-"), "발급 ID·Prefix 불일치")
        require(Path(rel).name.startswith(ident+" - "), "파일명과 ID 불일치")
        require(archived or rel.startswith(dest+"/"), "scope·집계 경로 불일치")
        if scope=="project" and not archived:
            project(pid, env)
        if "record_kind" in a:
            require(any(t.get("type")==kind and t.get("record_kind")==a["record_kind"] for t,_ in catalog.values()), "record_kind와 type 불일치")
    for target in a.get("related_project_ids", []):
        project(target, env)
    for link in a.get("related", []):
        require(re.fullmatch(r"\[\[[^\]\n]+\]\]", link), "related에는 Wikilink 필요")


def inventory(include_settings=False):
    files = []
    for base, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {".git","__pycache__"} and (include_settings or d!=".obsidian")]
        for d in dirs:
            safe((Path(base)/d).relative_to(ROOT))
        for name in names:
            rel = (Path(base)/name).relative_to(ROOT).as_posix()
            safe(rel)
            files.append(rel)
    return files


def link_errors(text, rel, files):
    # 코드 예제는 링크로 해석하지 않는다. 상대경로는 Vault 내부에서만 해석한다.
    clean = re.sub(r"\x60[^\x60\n]+\x60", "", FENCE.sub("", text))
    targets = [m.group(1).replace("\\|","|").split("|")[0] for m in WIKI.finditer(clean)]
    targets += [unquote(m[1].strip("<>")) for m in LOCAL_LINK.finditer(clean) if not re.match(r"^[a-z][a-z\d+.-]*:", m[1].strip("<>"),re.I)]
    errors = []
    for target in targets:
        name = target.split("#")[0]
        if not name:
            continue
        candidates = [name, name+".md", (Path(rel).parent/name).as_posix(), (Path(rel).parent/(name+".md")).as_posix()]
        if any(os.path.normpath(c).replace("\\","/") in files for c in candidates):
            continue
        matches = [p for p in files if "/" not in name and Path(p).name in {name, name+".md"}]
        if len(matches)!=1:
            errors.append(target)
    return errors


def scan():
    files = inventory()
    catalog = templates()
    records, issues = {}, []
    ids = defaultdict(list)
    for rel in files:
        if not rel.endswith(".md"):
            continue
        text = read(safe(rel))
        managed = rel.startswith(("10 - Personal/Records/","20 - Corporate/Records/")) or bool(re.match(r"^30 - Projects/[^/]+/Records/", rel))
        legacy = rel.startswith(("Integration-Test/","Knap-Test/"))
        if rel.startswith(SYS+"/Templates/"):
            continue
        if legacy and not re.search(r"(?m)^id:\s*[\x22\x27]?(?:PRJ-|PER-|COR-|SHR-)", text):
            continue
        try:
            a, _ = parse(text)
            if a.get("id") or managed or re.match(r"^30 - Projects/[^/]+/[^/]+ - Project\.md$",rel) or re.match(r"^(PER|COR|SHR|PRJ)-",Path(rel).name) and " - Dashboard" not in rel:
                if isinstance(a.get("id"), str):
                    ids[a["id"]].append(rel)
                validate(a, rel, catalog, archived=rel.startswith("90 - Archive/"))
                records[rel] = a
            if managed or a.get("id") or rel.startswith(("00 - Home/","60 - MOC/",SYS+"/Workflows/",SYS+"/Guidelines/")) or rel.endswith("Dashboard.md"):
                for target in link_errors(text, rel, files):
                    issues.append(f"{rel} → 미해결 링크/첨부: {target}")
        except (ValueError,TypeError,KeyError,yaml.YAMLError) as e:
            issues.append(f"{rel}: {e}")
    issues.extend(f"중복 ID {k}: {v}" for k,v in ids.items() if len(v)>1)
    return files, records, issues


def atomic(path, content, replace=False):
    # 임시 파일을 같은 볼륨에 완전히 기록한 뒤 게시한다. link는 기존 대상에 실패한다.
    fd, tmp = tempfile.mkstemp(prefix=".phase-d-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        if replace:
            os.replace(tmp, path)
        else:
            os.link(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)


@contextmanager
def lock():
    path = safe(STATE+"/records.lock")
    path.parent.mkdir(exist_ok=True)
    with path.open("a+b") as stream:
        # Windows의 바이트 범위 잠금은 프로세스 종료 시 OS가 해제한다.
        stream.seek(0)
        try:
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as e:
            raise ValueError("업무 ID 발급 중. 동일 요청으로 재시도하십시오.") from e
        try:
            yield
        finally:
            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)


def requests(p):
    # 입력도 Vault 경계를 검사한다. 부모/형제 Vault의 자료를 자동으로 읽지 않는다.
    if p.is_absolute():
        require(p.is_relative_to(ROOT), "입력 파일은 Vault 내부에 있어야 합니다.")
        p = p.relative_to(ROOT)
    p = safe(p)
    if p.suffix.lower()==".csv":
        with p.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            require(reader.fieldnames and len(set(reader.fieldnames))==len(reader.fieldnames),"CSV 헤더 누락/중복")
            rows = [{k:v for k,v in r.items() if v not in ("",None)} for r in reader]
            for r in rows:
                if "properties" in r:
                    r["properties"] = json.loads(r["properties"])
    else:
        require(p.suffix.lower()==".json", "JSON 또는 CSV 입력 필요")
        rows = json.loads(read(p))
        rows = rows if isinstance(rows,list) else [rows]
    require(rows and all(isinstance(r,dict) for r in rows), "빈 배치 또는 입력 객체 오류")
    return rows


def process(rows, apply):
    files, records, issues = scan()
    require(not issues, "기존 무결성 오류: "+" | ".join(issues[:4]))
    catalog = templates()
    journals = {}
    allocated = {a["id"] for a in records.values()}
    destinations = set(rel.casefold() for rel in files)
    reserved = set()
    for rel in files:
        if rel.startswith(STATE+"/") and rel.endswith(".json"):
            j = json.loads(read(safe(rel)))
            require(j["key"] not in journals and Path(rel).stem==sha(j["key"].encode()), "발급 영수증 키 충돌")
            require(isinstance(j["id"],str) and re.fullmatch(RID,j["id"]) and j["id"] not in reserved, "영수증 ID 오류/중복")
            require(not j["complete"] or records.get(j["path"],{}).get("id")==j["id"], "완료된 발급 원본 누락. 복구 확인 필요")
            require(not any(a["id"]==j["id"] and path!=j["path"] for path,a in records.items()),"예약 ID와 기존 원천 경로 충돌")
            reserved.add(j["id"])
            destinations.add(j["path"].casefold())
            journals[j["key"]] = j
            allocated.add(j["id"])
    sources = {a.get("source") for a in records.values() if a["type"]=="reference" and a.get("source")}
    seen, planned = set(), []
    for r in rows:
        require(set(r)<=set("key scope project_id type template environment title body properties".split()), "미지원 입력 키")
        key = r.get("key")
        require(isinstance(key,str) and re.fullmatch(r"[A-Za-z0-9._-]{1,100}",key) and key not in seen, "요청 키 누락/중복")
        seen.add(key)
        require(r.get("environment")=="test", "운영 비활성 상태. test만 발급 가능")
        title = win_name(r.get("title"))
        kind, scope, pid = r["type"], r["scope"], r.get("project_id")
        require(r["template"] in catalog, "미등록 서식")
        defaults, body = catalog[r["template"]]
        require(kind==defaults["type"] and kind!="project", "서식과 문서 유형 불일치")
        if defaults.get("scope")=="project":
            require(scope=="project","프로젝트 전용 서식")
        directory = folder(scope, kind, pid)
        require(safe(directory).is_dir(), "대상 폴더 없음")
        prefix = (pid or {"personal":"PER","corporate":"COR","shared":"SHR"}[scope])+"-"+RULES["prefixes"][kind]+"-"
        props = r.get("properties",{})
        require(isinstance(props,dict) and set(props)<=OPTIONAL, "Properties 키 또는 타입 오류")
        digest = sha(json_bytes(r))
        prior = journals.get(key)
        if prior:
            require(prior["input"]==digest, "동일 요청 키에 다른 입력")
            ident, created = prior["id"], prior["created"]
        else:
            seq = max((int(i[-4:]) for i in allocated if i.startswith(prefix) and re.fullmatch(RID,i)), default=0)+1
            require(seq<=9999, "일련번호 소진")
            ident, created = prefix+f"{seq:04}", date.today().isoformat()
        rel = directory+"/"+ident+" - "+title+".md"
        dest = safe(rel)
        require(not prior or prior["path"]==rel, "발급 이력·현재 경로 불일치")
        # 기존 사용자의 본문 편집은 존중한다. 완료 후 누락된 파일은 자동 재생성하지 않는다.
        if prior and prior["complete"]:
            require(rel in records and records[rel]["id"]==ident, "이전 발급 원본 누락/이동. 복구 검토 필요")
            planned.append(("existing",prior,None))
            continue
        require(not any(path.casefold().startswith((directory+"/").casefold()) and
                        Path(path).stem.partition(" - ")[2].casefold()==title.casefold() and path!=rel.casefold()
                        for path in destinations), "동일 영역·제목 기록 존재")
        if not prior and kind=="reference" and props.get("source"):
            require(isinstance(props["source"],str) and props["source"] not in sources, "이미 등록된 Reference 출처")
            sources.add(props["source"])
        if not prior:
            require(rel.casefold() not in destinations, "대상 파일 충돌")
        a = {**defaults,**props,"id":ident,"scope":scope,"created":created,"environment":"test"}
        if pid:
            a["project_id"] = pid
        validate(a, rel, catalog)
        require("body" not in r or isinstance(r["body"],str) and r["body"].strip(), "본문 문자열 필요")
        body = "# "+title+"\n\n"+r["body"].strip() if "body" in r else body.strip().replace("{{title}}",title).replace("{{date:YYYY-MM-DD}}",created)
        output = "---\n" + yaml.safe_dump(a, allow_unicode=True, sort_keys=False) + "---\n\n"+body+"\n"
        require("{{" not in output and "}}" not in output, "미치환 토큰")
        validate(parse(output)[0],rel,catalog)
        data = output.encode("utf-8")
        j = {"key":key,"input":digest,"id":ident,"path":rel,"created":created,"sha256":sha(data),"complete":False}
        if prior:
            require(prior==j, "부분 발급 이후 서식/출력 변경. 수동 복구 필요")
            if dest.exists():
                require(sha(dest.read_bytes())==j["sha256"], "부분 발급 원본 충돌")
        allocated.add(ident)
        destinations.add(rel.casefold())
        planned.append(("resume" if prior else "new",j,data))
    targets = files + [j["path"] for _,j,_ in planned]
    result = []
    for action,j,data in planned:
        if data:
            broken = link_errors(data.decode(),j["path"],targets)
            require(not broken, f"미해결 링크/첨부: {broken}")
    for action,j,data in planned:
        if apply and data is not None:
            receipt = safe(STATE+"/"+sha(j["key"].encode())+".json")
            if action=="new":
                atomic(receipt,json_bytes(j))
            dest = safe(j["path"])
            if action=="new" or not dest.exists():
                atomic(dest,data)
            require(sha(dest.read_bytes())==j["sha256"], "게시 후 해시 불일치. 예약 유지")
            validate(parse(read(dest))[0],j["path"],catalog)
            atomic(receipt,json_bytes({**j,"complete":True}),replace=True)
        result.append({"result":action,"id":j["id"],"path":j["path"]})
    return result


def query(base, view):
    exe = shutil.which("Obsidian.com")
    require(exe, "Obsidian CLI 미발견")
    proc = subprocess.run([exe,"vault=Codex-Lab","base:query","path=70 - Databases/"+base+".base",
                           "view="+view,"format=json"],capture_output=True,encoding="utf-8",timeout=25)
    require(proc.returncode==0, "Obsidian CLI 오류: "+proc.stderr)
    rows = json.loads(proc.stdout)
    require(isinstance(rows,list), "Base 응답 형식 오류")
    return [row["path"] for row in rows]


def audit(engine):
    files, records, errors = scan()
    counts = Counter((a["environment"],a["scope"],a["type"]) for p,a in records.items() if not p.startswith("90 - Archive/"))
    catalog = templates()
    warnings = []
    dashboard_embeds = 0
    base_views = {}
    checks = {}
    issued = set()
    for p in files:
        try:
            if p.startswith(STATE+"/") and p.endswith(".json"):
                j = json.loads(read(safe(p)))
                require(j["id"] not in issued and Path(p).stem==sha(j["key"].encode()), "영수증 중복/이름 오류")
                issued.add(j["id"])
                require(j["complete"] and records.get(j["path"],{}).get("id")==j["id"], "발급 미완료 또는 원본 위치 불일치")
            is_project = p.startswith(PROJECTS+"/") and p.endswith(" - Dashboard.md")
            if is_project or p in {"00 - Home/Global Home.md","00 - Home/Test Dashboard.md","00 - Home/Portfolio Dashboard.md",
                                    "10 - Personal/Personal Dashboard.md","20 - Corporate/Corporate Dashboard.md"}:
                a,body = parse(read(safe(p)))
                if is_project:
                    pid = Path(p).parent.name
                    master = records.get(f"{PROJECTS}/{pid}/{pid} - Project.md",{})
                    require(a.get("project_id")==pid and a.get("scope")=="project" and a.get("environment")==master.get("environment"), "Dashboard 컨텍스트 불일치")
                for base,view in re.findall(r"!\[\[70 - Databases/([^#]+)\.base#([^\]]+)\]\]",body):
                    if base not in base_views:
                        views = yaml.safe_load(read(safe("70 - Databases/"+base+".base")))["views"]
                        base_views[base] = {v["name"]:v["filters"] for v in views}
                    clause = base_views[base][view]
                    if is_project:
                        support = view in {"Project Corporate Support","Project Shared References"}
                        expected_owner = "list(note.related_project_ids).contains(this.project_id)" if support else "note.project_id == this.project_id"
                        expected_scope = "project" if not support else ("corporate" if view=="Project Corporate Support" else "shared")
                        require(base in {"Work Register","Task Register"} and expected_owner in clause and f'note.scope == "{expected_scope}"' in clause
                                and "note.environment == this.environment" in clause, "프로젝트 소유/지원/환경 필터 오류")
                    else:
                        env = "test" if p=="00 - Home/Test Dashboard.md" else "production"
                        require(f'note.environment == "{env}"' in clause, "Dashboard 환경 필터 오류")
                    dashboard_embeds += 1
        except (ValueError, OSError, KeyError, StopIteration) as e:
            errors.append(f"{p}: {e}")
    require(catalog,"업무 서식 없음")
    if engine:
        require(ROOT.name=="Codex-Lab", "실제 CLI 조회는 Codex-Lab에서 실행")
        try:
            live = {p:a for p,a in records.items() if not p.startswith("90 - Archive/")}
            for env in RULES["environments"]:
                suffix = env.title()
                group = {p:a for p,a in live.items() if a["environment"]==env}
                work = {p:a for p,a in group.items() if a["type"]!="project"}
                expected = {("Project Register","Portfolio "+suffix):set(group)-set(work),
                            ("Work Register","All Records "+suffix):set(work),
                            ("Work Register","Portfolio Records "+suffix):{p for p,a in work.items() if a["scope"]=="project"},
                            ("Work Register","Corporate Support "+suffix):{p for p,a in work.items() if a["scope"]=="corporate" and a.get("related_project_ids")},
                            ("Task Register",suffix):{p for p,a in work.items() if a["type"] in {"task","action","issue"}}}
                # 운영 표에 유입된 행은 실제 소유 경로와 환경을 다시 검사한다.
                for base in ("Project Register","Task Register","Work Register"):
                    for v in yaml.safe_load(read(safe("70 - Databases/"+base+".base")))["views"]:
                        if env=="production" and v["name"].endswith("Production"):
                            expected.setdefault((base,v["name"]),None)
                for (base,view),paths in expected.items():
                    rows = query(base,view)
                    checks[base+" / "+view] = len(rows)
                    require(len(rows)==len(set(rows)) and set(rows)<=set(group), "환경/중복 행: "+view)
                    if paths is not None:
                        require(set(rows)==paths, "원천 집합 불일치: "+view)
            # 전역 미해결에는 보호된 예전 튜토리얼 링크가 있다. 신규 출발 파일은 실패로 분리한다.
            proc = subprocess.run([shutil.which("Obsidian.com"),"vault=Codex-Lab","unresolved","verbose"],
                                  capture_output=True,encoding="utf-8",timeout=25)
            require(proc.returncode==0,"Obsidian 미해결 링크 조회 오류")
            for line in proc.stdout.splitlines():
                if not line.strip() or line.startswith("No unresolved"):
                    continue
                fields = line.split("\t")
                require(len(fields)>=3 and fields[1].isdigit(),"미해결 링크 응답 형식 오류")
                if all(s.strip() in {"환영합니다!.md","Obsidian CLI Guide.md"} or s.strip().startswith(("Integration-Test/","Knap-Test/")) for s in fields[2].split(",")):
                    warnings.append("기존 자료 링크: "+line)
                else:
                    errors.append("미해결 링크: "+line)
        except (ValueError, OSError, subprocess.SubprocessError, KeyError) as e:
            errors.append(str(e))
    return {"status":"FAIL" if errors else ("WARNING" if warnings else "PASS"),"errors":errors,"warnings":warnings,
            "dashboard_embeds":dashboard_embeds,
            "engine_status":"PASS" if engine and not errors else ("FAIL" if engine else "UNVERIFIED"),
            "legacy_links":"기존 시험·루트 문서의 미해결 링크는 warnings에 분리한다.",
            "unique_records":len(records),"counts":{"/".join(k):v for k,v in sorted(counts.items())},"queries":checks}


def manifest():
    # 내용은 출력하지 않고 상대경로와 SHA-256만 남긴다. 앱 상태 파일도 비교 대상이다.
    result = {}
    for rel in sorted(inventory(include_settings=True)):
        with safe(rel).open("rb") as stream:
            result[rel] = hashlib.file_digest(stream,"sha256").hexdigest()
    return result


def compare(before, after):
    require(isinstance(before,dict) and all(isinstance(k,str) and isinstance(v,str) and re.fullmatch(r"[0-9a-fA-F]{64}",v) for k,v in before.items()),"해시 목록 형식 오류")
    changes = sorted(k for k in before.keys() & after.keys() if before[k].lower()!=after[k])
    return {"added":sorted(after.keys()-before.keys()),"missing":sorted(before.keys()-after.keys()),"changed":changes}


def main():
    global RULES
    RULES = json.loads(read(safe(SYS+"/Schemas/Workspace Rules.json")))
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command",required=True)
    snapshot = commands.add_parser("manifest",help="경로·SHA-256 출력 또는 표준입력 기준과 비교")
    snapshot.add_argument("--compare-stdin",action="store_true")
    check = commands.add_parser("audit", help="읽기 전용 검사")
    check.add_argument("--engine",action="store_true",help="Obsidian 실행 중 실제 Base와 대조")
    create = commands.add_parser("create", help="요청 JSON/CSV 검증 및 발급")
    create.add_argument("input",type=Path)
    create.add_argument("--apply",action="store_true")
    create.add_argument("--project",help="지정한 한 프로젝트의 소유 기록만 허용")
    args = parser.parse_args()
    if args.command=="manifest":
        current = manifest()
        out = compare(json.load(sys.stdin),current) if args.compare_stdin else current
    elif args.command=="audit":
        out = audit(args.engine)
    else:
        rows = requests(args.input)
        if args.project:
            require(re.fullmatch(PID,args.project) and all(r.get("scope")=="project" and r.get("project_id")==args.project for r in rows), "승인된 프로젝트 범위 밖 입력")
        if args.apply:
            with lock():
                results = process(rows,True)
        else:
            results = process(rows,False)
        out = {"mode":"apply" if args.apply else "dry-run","records":results}
    print(json.dumps(out,ensure_ascii=False,indent=2))
    return 1 if out.get("status")=="FAIL" else 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError, TypeError, OSError, KeyError, yaml.YAMLError) as error:
        print("검사/발급 중단: "+str(error),file=sys.stderr)
        sys.exit(1)
