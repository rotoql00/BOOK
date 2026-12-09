# STEP 09 · Integration Test Report

- 대상 Vault · Codex-Lab
- 실행일 · 2026-12-09 (Asia/Seoul)
- 작업 범위 · `C:/Users/TTK224/Documents/Codex-Lab/Integration-Test`
- 종합 상태 · **PASS (CLI와 파일 기반 통합 검증)**. 승인된 Windows PowerShell 5.1 복구에서 Activity 6개, Defuddle 본문 추출, Obsidian CLI 및 Bases 엔진 조회를 확인했다. 앱의 시각적 렌더링은 UNVERIFIED다.

## STEP 09-01~09-08 검증 결과

단계별 원본 제목은 제공되지 않아 이 보고서에서는 STEP 09의 작업 흐름 순으로 하위 번호를 부여했다.

| Category | Test Item | Status | Evidence | Remarks |
|---|---|---|---|---|
| 09-01 | Vault 범위와 충돌 | PASS | 루트 실제 경로 확인, 사전 목록에 Integration-Test 없음, 신규 디렉터리 생성 성공 | 신규 파일에는 배타적 생성 플래그 적용 |
| 09-02 | CSV 입력·집계 | PASS | 입력 6행, ID 6개 고유, 완료 2·진행 1·미착수 3, 평균 43.33% | (100 + 100 + 60 + 0 + 0 + 0) ÷ 6, 소수 둘째 자리 반올림 |
| 09-02 | Markdown·Properties 템플릿 | PASS | 템플릿에 지정 7개 키와 본문 5개 구역 작성 및 확인 | 숫자 progress, 선행 없는 첫 행은 null, 나머지는 전체 경로 Wikilink, 공통 태그 integration-test/epod |
| 09-03 | Knap Dry Run·실제 배치 | PASS | Knap 0.6.0에서 validate 성공, Dry Run 6개, 배치 종료 코드 0 | 대상 폴더가 비어 있음을 확인하고 덮어쓰기 옵션 없이 실행 |
| 09-03 | 출력 건수 및 Properties 동등성 | PASS | CSV 6행과 Markdown 6개 대응. Obsidian JSON Properties 6개 및 파일 대조 | 문자열 4개, progress 숫자, predecessor null 또는 Wikilink, 태그 배열. FS 링크 5개 |
| 09-04 | Bases 파일 구조·범위 | PASS | JSON 호환 YAML을 다시 파싱. View 5개, 정확한 Activity 상위 폴더 및 md·EPOD 필터, 정렬·열·수식·집계 참조 확인 | Remaining Activities는 진행 중과 미착수. 기대 View 건수 순서대로 6·2·1·3·4 |
| 09-04 | Bases 앱 표시·쿼리 | PASS | Obsidian.com base:query의 5개 View가 순서대로 6·2·1·3·4행 반환 | Activity 폴더로 범위 제한, ID 오름차순, 잔여 진도 수식 확인. 표와 집계 행의 화면 표시는 UNVERIFIED |
| 09-05 | Canvas 파일 구조·FS 연결 | PASS | JSON 파싱, File Node 6개, FS Edge 5개, 11개 ID 고유, 참조·방향 정상, 중복·순환 없음 | Node 파일 경로 값은 CSV ID 및 Dashboard 링크와 일치. 상태 색상 3종 |
| 09-05 | Canvas 파일 존재·앱 렌더링 | PASS | File Node 대상 6/6 존재, CSV와 FS Edge 5개 일치 | Canvas 화면 표시는 UNVERIFIED. CPM 계산은 수행하지 않음 |
| 09-06 | Defuddle 공식 자료 추출 | PASS | Defuddle 0.19.13, 종료 코드 0, 제목 Obsidian CLI, 본문 32,631자 | 기존 직접 웹 열람 기록을 보존하고 실제 추출 결과를 추가 |
| 09-07 | Obsidian CLI 조회 | PASS | Obsidian 1.15.1. Vault 실제 루트 일치, 폴더 7개, Activity·Properties 6개, 태그 6건 | EPOD_20030 검색 2개, 나가는 링크 1개, 역링크 3개. Bases 5개 View 조회 성공 |
| 09-08 | Dashboard와 통합 보고서 | PASS | 관리 자료 4개와 Activity 6개 링크 대상 확인, 상태 2·1·3과 평균 43.33% 일치 | 정적 스냅샷. Mermaid 화면 표시는 UNVERIFIED |

## 실제 실행 및 참조

- PowerShell 본문에 넣은 `Get-Item`, `Get-Command`, `Get-Content`, `Get-ChildItem`, `git status --short`는 프로세스 생성 실패로 실행되지 않았다. Windows PowerShell 경로 및 프로필 미사용 옵션을 지정해 재시도했으나 런타임이 동일 PowerShell 실행 경로에서 액세스 거부를 반환했다.
- Node REPL에서 `where.exe` 실행을 시도했지만 `spawn EPERM`이 반환됐다. 도구의 미설치 여부까지는 판단할 수 없다.
- 실제 실행은 Node REPL의 `realpath`, `readdir`, `mkdir`, `writeFile`, `readFile`, `stat`, `JSON.parse` 및 단언 검증이다. 공식 CLI와 Bases 구문 문서는 웹 도구로 열람했다.
- 지침 및 Reference · 제공된 Global/Vault AGENTS.md, `obsidian.md` §2–6·8–9.
- 참조 스킬 · `obsidian-markdown`, `obsidian-bases`, `json-canvas`, `obsidian-cli`, `defuddle`, `knap`, `superpowers:verification-before-completion`.
- 공식 문서 · [Obsidian CLI](https://help.obsidian.md/cli), [Bases 구문](https://help.obsidian.md/bases/syntax).

## 생성 목록

```text
Integration-Test/
  00 - Project Dashboard.md
  01 - Data/activities.csv
  02 - Templates/Activity Template.md
  03 - Activities/EPOD_20010.md ~ EPOD_20060.md  (10 단위, 6개)
  04 - Bases/Activity Register.base
  05 - Canvas/EPOD Commissioning Logic.canvas
  06 - Knowledge/Obsidian CLI Reference.md
  07 - Reports/Integration Test Report.md
```

최초 작업에서는 기존 파일에 쓰기·삭제 작업을 하지 않았다. 복구에서는 기존 CSV·Template·Bases·Canvas를 보존하고 Activity 6개를 신규 생성했다. Integration-Test 안에서 Dashboard의 생성 대기 안내, Knowledge 문서의 추출 기록, 본 보고서만 갱신했다.

## 복구 실행 기록

기본 샌드박스에서 발생한 기존 PowerShell 시작 오류는 그대로 기록한다. 범위가 제한된 require_escalated 승인 후 실행 도구의 바깥 셸에서 PowerShell 7.7.0이 확인됐다. 복구 명령은 명시적으로 호출한 Windows PowerShell 5.1.26100.10068에서 실행했다.

- 실행 파일 · `C:/Windows/System32/WindowsPowerShell/v1.0/powershell.exe` (`-NoProfile -NonInteractive`)
- Knap · `knap.cmd --version`, `batch --help`, `validate`, `batch`의 `--dry-run` 및 실제 실행. 기존 CSV, 템플릿 및 Activity 출력 폴더 사용. 파일명 패턴은 `{{ activity_id | safe_name }}.md`.
- Defuddle · `defuddle.cmd --version` 및 `defuddle.cmd parse https://help.obsidian.md/cli --md --json`.
- Obsidian · `Obsidian.com vault="Codex-Lab"` 뒤에 `help`, `version`, `vault`, `folder`, `files`, `properties`, `tags`, `tag`, `search`, `links`, `backlinks`, `base:query` 실행. 검색은 Activity 폴더로 제한했다.
- EPOD_20030의 나가는 링크는 EPOD_20020이다. 역링크는 EPOD_20040, Dashboard, Canvas다.
- Node REPL로 Activity 6개의 Properties 및 FS 링크를 CSV와 대조하고 Canvas 노드·Edge와 Dashboard 링크의 대상 파일을 확인했다.
- 디버깅에 추가 참조한 스킬 · `superpowers:systematic-debugging`.

## 남은 미검증 항목 및 활용

Bases의 필터·행 데이터·잔여 진도 수식은 앱의 CLI 엔진에서 확인했다. Bases 집계 행, Canvas, Mermaid의 시각적 렌더링은 직접 확인하지 않았다. 이 테스트의 Activity ID를 활용하는 일정·시운전 증빙 연결 방식은 공식 일정과 승인된 시운전 기준에 맞춰 적용할 수 있다.
