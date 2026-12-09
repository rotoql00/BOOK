"""Phase D 회귀 시험. 생성기와 템플릿만 임시 루트로 복사하고 가상 입력으로 검사한다."""
import csv
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from unittest.mock import patch

import yaml

HERE = Path(__file__).resolve().parent


def main():
    with tempfile.TemporaryDirectory(prefix="codex-lab-phase-d-") as tmp:
        root = Path(tmp)/"fixture"
        system = root/"80 - System"
        scripts = system/"Scripts"
        scripts.mkdir(parents=True)
        for name in ("Templates","Schemas"):
            shutil.copytree(HERE.parent/name, system/name)
        for name in ("Create-Project.mjs","work_records.py"):
            shutil.copyfile(HERE/name,scripts/name)
        for folder in ("30 - Projects","90 - Archive","10 - Personal/Records","20 - Corporate/Records","40 - Knowledge","50 - Resources"):
            (root/folder).mkdir(parents=True)
        shutil.copytree(HERE.parents[1]/"70 - Databases",root/"70 - Databases")
        (root/"00 - Home").mkdir()
        (root/"00 - Home/Portfolio Dashboard.md").write_text("# Fixture portfolio\n",encoding="utf-8")
        spec = importlib.util.spec_from_file_location("fixture_records",scripts/"work_records.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.RULES = json.loads(mod.read(system/"Schemas/Workspace Rules.json"))
        passed = []

        def check(label, condition):
            if not condition:
                raise AssertionError(label)
            passed.append(label)

        def rejected(label, fn):
            try:
                fn()
            except (ValueError,OSError,TypeError,KeyError):
                passed.append(label)
                return
            raise AssertionError(label)

        def execute(args, ok=True):
            p = subprocess.run(args,capture_output=True,encoding="utf-8",env={**os.environ,"PYTHONUTF8":"1"})
            if ok and p.returncode:
                raise ValueError(p.stdout+p.stderr)
            return p

        def manifest():
            return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in root.rglob("*") if p.is_file()}

        def publish(rows):
            with mod.lock():
                return mod.process(rows,True)

        def write_json(p,v):
            p.write_text(json.dumps(v,ensure_ascii=False),encoding="utf-8")

        rejected("Vault 외부 입력 경로",lambda:mod.requests(Path(tmp)/"external.csv"))
        row = dict(key="alpha",scope="personal",type="task",template="Task",environment="test",title="검증 과제")
        before = manifest()
        plan = mod.process([row],False)[0]
        check("dry-run 무변경",before==manifest())
        fixed = {**row,"scope":"project","project_id":"PRJ-0001","type":"action","template":"Action Item"}
        p = execute(["node",str(scripts/"Create-Project.mjs"),"PRJ-0001","Fixture","General Project","test"])
        check("기존 프로젝트 생성기와 호환",p.returncode==0)
        sample=[]
        for i,(name,(defaults,_)) in enumerate(mod.templates().items()):
            scope=defaults.get("scope") or "personal"
            rec={**row,"key":f"form-{i}","title":f"양식 검증 {i}","type":defaults["type"],"template":name,"scope":scope}
            if scope=="project":
                rec["project_id"]="PRJ-0001"
            sample.append(rec)
        check("23종 서식 발급 Dry Run",len(mod.process(sample,False))==23)
        p = execute(["node",str(scripts/"Create-Project.mjs"),"PRJ-0002","Fixture","General Project","production"],False)
        check("프로젝트 production 차단",p.returncode!=0 and not (root/"30 - Projects/PRJ-0002").exists())
        for label,changes in [("운영 기록 차단",{"environment":"production"}),("경로 이탈 거부",{"title":"../other"}),
              ("잘못된 프로젝트 ID",{"scope":"project","project_id":"PRJ-0000"}),("미등록 프로젝트",{"scope":"project","project_id":"PRJ-0042"}),
              ("속성 타입 오류",{"properties":{"priority":"1"}}),("미정의 상태",{"properties":{"status":"unknown"}}),
              ("필수 유형 누락",{"type":None}),("YAML 관련 링크 누락",{"properties":{"related":["[[존재하지않는문서]]"]}}),
              ("첨부 누락",{"body":"![[missing-phase-d.pdf]]"}),("자동 할당 ID 주입",{"id":"PER-TSK-9999"})]:
            rejected(label, lambda:mod.process([{**row,**changes}],False))
        with mod.lock():
            command = [sys.executable,"-B",str(scripts/"work_records.py"),"create",str(root/"input.json"),"--apply"]
            write_json(root/"input.json",row)
            p=execute(command,False)
            check("별도 프로세스 동시 잠금",p.returncode!=0 and "발급 중" in p.stderr)
        p=execute(command+["--project","PRJ-0001"],False)
        check("승인 프로젝트 외 쓰기 거부",p.returncode!=0 and "프로젝트 범위" in p.stderr)
        first=publish([row])[0]
        target=root/first["path"]
        target.write_text(mod.read(target)+"\n사용자 편집\n",encoding="utf-8")
        before=manifest()
        check("사용자 편집 및 재실행 보존",publish([row])[0]["result"]=="existing" and before==manifest())
        rejected("동일 키 다른 요청",lambda:publish([{**row,"title":"다른 제목"}]))
        rejected("동일 제목 다른 키",lambda:publish([{**row,"key":"duplicate"}]))
        p2={**row,"key":"beta","title":"복구 대상"}
        real_atomic=mod.atomic
        def stop_after_reserve(path,data,replace=False):
            if path.suffix==".md":
                raise OSError("격리 시험 중단점")
            return real_atomic(path,data,replace)
        with patch.object(mod,"atomic",stop_after_reserve):
            rejected("예약 직후 부분 실패",lambda:publish([p2]))
        rejected("중단된 제목의 이중 발급 차단",lambda:publish([{**p2,"key":"another-request"}]))
        second=mod.process([p2],False)[0]
        target2=root/second["path"]
        target2.write_text("기존 사용자 파일",encoding="utf-8")
        rejected("기존 파일 충돌",lambda:publish([p2]))
        check("충돌 원본 보존",target2.read_text(encoding="utf-8")=="기존 사용자 파일")
        target2.unlink()  # 여기서 만든 격리 충돌 fixture만 제거한다.
        check("예약 번호 재사용 복구",publish([p2])[0]["id"]==second["id"])
        p3={**row,"key":"gamma","title":"게시 후 중단"}
        def stop_before_complete(path,data,replace=False):
            if replace:
                raise OSError("완료 영수증 전 중단")
            return real_atomic(path,data,replace)
        with patch.object(mod,"atomic",stop_before_complete):
            rejected("게시 후 부분 실패",lambda:publish([p3]))
        check("게시 후 재시도",publish([p3])[0]["result"]=="resume")
        archived=root/"90 - Archive"/"PER-TSK-0040 - 과거 발급.md"
        archived.write_text(mod.read(target).replace(first["id"],"PER-TSK-0040"),encoding="utf-8")
        check("보관 번호 이후 발급",mod.process([{**row,"key":"later","title":"후속"}],False)[0]["id"]=="PER-TSK-0041")
        before=manifest()
        check("읽기 전용 audit 2회",mod.audit(False)["status"]=="PASS" and mod.audit(False)["status"]=="PASS" and before==manifest())
        for label,mutate in [
            ("감사 중복 ID",lambda a:a),
            ("감사 필수 속성 누락",lambda a:{k:v for k,v in a.items() if k!="created"}),
            ("감사 실제 ID 오류",lambda a:{**a,"id":"PER-TSK-0000"}),
            ("감사 scope 오류",lambda a:{**a,"scope":"corporate"}),
            ("감사 환경 오류",lambda a:{**a,"environment":"demo"}),
            ("감사 타입 오류",lambda a:{**a,"owner":["팀"]}),
            ("감사 상태 오류",lambda a:{**a,"status":"미확인"})]:
            a,_=mod.parse(mod.read(target))
            bad=target.parent/(a["id"]+" - 격리 검사.md")
            bad.write_text("---\n"+yaml.safe_dump(mutate(a),allow_unicode=True)+"---\n",encoding="utf-8")
            expected={"감사 중복 ID":"중복 ID","감사 필수 속성 누락":"필수 속성 누락","감사 실제 ID 오류":"발급 ID",
                      "감사 scope 오류":"발급 ID","감사 환경 오류":"environment 오류","감사 타입 오류":"텍스트 필요","감사 상태 오류":"status"}[label]
            errors=mod.audit(False)["errors"]
            check(label,any(expected in err for err in errors))
            bad.unlink()
        # Knap 출력은 신규 스테이징에서만 만든다. 등록·재실행 권한은 발급기 하나가 갖는다.
        knap=shutil.which("knap.cmd")
        if not knap:
            raise RuntimeError("Knap 미설치")
        tpl=Path(tmp)/"body.knap"
        tpl.write_text("# {{ title }}\n\n{{ detail }}\n",encoding="utf-8")
        input_csv=Path(tmp)/"batch.csv"
        with input_csv.open("w",newline="",encoding="utf-8") as ff:
            writer=csv.DictWriter(ff,fieldnames=["title","detail"])
            writer.writeheader()
            writer.writerows([{"title":t,"detail":"검토 근거 "+t} for t in ("모의 항목 A","모의 항목 B")])
        stage=Path(tmp)/"stage"
        args=[knap,"batch",str(tpl),"--data",str(input_csv),"--output-dir",str(stage)]
        execute([knap,"validate",str(tpl)])
        execute(args+["--dry-run"])
        check("Knap Dry Run",not list(stage.glob("*.md")))
        execute(args)
        outputs=sorted(stage.glob("*.md"))
        check("Knap CSV 2건",len(outputs)==2 and all("검토 근거" in mod.read(p) for p in outputs))
        check("Knap 동일 출력 충돌",execute(args,False).returncode!=0)
        batch=[{**row,"key":"batch-"+p.stem,"title":"일괄 "+p.stem,"body":mod.read(p).split("\n",1)[1].strip()} for p in outputs]
        inp=root/"request.csv"
        with inp.open("w",newline="",encoding="utf-8") as ff:
            writer=csv.DictWriter(ff,fieldnames=batch[0])
            writer.writeheader()
            writer.writerows(batch)
        published=publish(mod.requests(inp))
        before=manifest()
        check("CSV 등록·JSON 재실행",len({r["id"] for r in published})==2 and all(r["result"]=="existing" for r in publish(batch)) and before==manifest())
        hashes=mod.manifest()
        check("해시 비교 무변경",mod.compare(hashes,mod.manifest())=={"added":[],"missing":[],"changed":[]})
        target.write_text(mod.read(target)+"\\n확인\\n",encoding="utf-8")
        check("해시 비교 변경 탐지",mod.compare(hashes,mod.manifest())["changed"]==[first["path"]])
        check("최종 격리 무결성",mod.audit(False)["status"]=="PASS")
        restored=Path(tmp)/"restored"
        shutil.copytree(root,restored)
        expected=mod.manifest()
        restored_files={p.relative_to(restored).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in restored.rglob("*") if p.is_file()}
        check("격리 백업 복원 해시",mod.compare(expected,restored_files)=={"added":[],"missing":[],"changed":[]})
        return passed


if __name__=="__main__":
    print(json.dumps(main(),ensure_ascii=False,indent=2))
