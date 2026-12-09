# 업무 기록 작성과 연결

## 원천 노트 발급

1. 소유 영역·유형을 정하고 [[ID and Naming Convention]]에 따라 기존 등록·보관 이력을 확인한다. 등록 담당자는 아래 발급기로 배타 잠금 안에서 다음 번호를 배정한다.
2. 소유 영역의 Records 또는 shared 지식·참고자료 폴더에 `ID - 제목.md`가 생성되는지 Dry Run으로 확인한다. 동일 ID·동일 목적의 기존 기록이 있으면 해당 기록을 사용한다.
3. 아래 서식의 frontmatter와 본문을 적용한다. 비어 있는 필수 id와 scope, project 소유의 project_id를 완성한 뒤 등록한다. 기본 환경은 test다. 순수 지식 메모는 본문만 사용할 수 있다.
4. [[Properties Dictionary]]와 [[Status Dictionary]]에서 상태·날짜·타입을 확인한다. 미확정 owner, due, priority는 생략한다. 상태 비대상에는 status를 추가하지 않는다.
5. related는 원천 노트를 가리키는 따옴표 처리된 Wikilink 목록이다. 작업 생성일과 변경일을 구분하고 근거가 변경되면 본문 이력에 변경 사유를 기록한다.

## 서식 적용 방법

23개 업무 서식은 Core Templates의 title 및 date:YYYY-MM-DD 토큰만 사용한다. Core Templates를 사용할 때는 해당 파일을 템플릿으로 삽입한다. 폴더 설정을 바꿀 수 없는 환경에서는 내용을 복사하고 두 값을 실제 제목·작성일로 치환한다. Codex 자동화에서도 두 값을 명시적으로 채우고 미치환 토큰을 점검한다. Knap은 전용 입력·서식으로 렌더링하는 별도 흐름이다. 기존 프로젝트 대표 노트 및 Dashboard의 코드 블록은 Create-Project.mjs 전용이다.

| 템플릿 | type | Prefix | record_kind |
|---|---|---|---|
| [[80 - System/Templates/Task Template\|Task]] | task | TSK | — |
| [[80 - System/Templates/Meeting Minutes Template\|Meeting Minutes]] | meeting | MTG | — |
| [[80 - System/Templates/Action Item Template\|Action Item]] | action | ACN | — |
| [[80 - System/Templates/Issue Template\|Issue]] | issue | ISS | — |
| [[80 - System/Templates/Risk Template\|Risk]] | risk | RSK | — |
| [[80 - System/Templates/Decision Template\|Decision]] | decision | DEC | — |
| [[80 - System/Templates/Milestone Template\|Milestone]] | milestone | MLS | — |
| [[80 - System/Templates/Activity Template\|Activity]] | activity | ACT | — |
| [[80 - System/Templates/Analysis Report Template\|Analysis Report]] | analysis | ANL | analysis-report |
| [[80 - System/Templates/Weekly Report Template\|Weekly Report]] | report | RPT | weekly-report |
| [[80 - System/Templates/Monthly Report Template\|Monthly Report]] | report | RPT | monthly-report |
| [[80 - System/Templates/Lessons Learned Template\|Lessons Learned]] | knowledge | KNW | lessons-learned |
| [[80 - System/Templates/Schedule Update Record Template\|Schedule Update Record]] | report | RPT | schedule-update |
| [[80 - System/Templates/Schedule Health Check Template\|Schedule Health Check]] | analysis | ANL | schedule-health-check |
| [[80 - System/Templates/Delay Analysis Template\|Delay Analysis]] | analysis | ANL | delay-analysis |
| [[80 - System/Templates/Recovery Plan Template\|Recovery Plan]] | analysis | ANL | recovery-plan |
| [[80 - System/Templates/Commissioning Record Template\|Commissioning Record]] | report | RPT | commissioning-record |
| [[80 - System/Templates/Knowledge Note Template\|Knowledge Note]] | knowledge | KNW | — |
| [[80 - System/Templates/Technical Reference Template\|Technical Reference]] | reference | REF | — |
| [[80 - System/Templates/Code Snippet Template\|Code Snippet]] | code_snippet | SNP | — |
| [[80 - System/Templates/Workflow Template\|Workflow]] | workflow | WFL | — |
| [[80 - System/Templates/Standard Template\|Standard]] | standard | STD | — |
| [[80 - System/Templates/Checklist Template\|Checklist]] | checklist | CHK | — |

## 관계 기록 원칙

| 출발 기록 | 연결할 원천 기록 | 연결 근거 |
|---|---|---|
| Meeting | Action · Issue · Risk · Decision | 회의에서 합의한 조치, 관측된 문제, 잠재 사건, 결정 요청 |
| Issue · Risk | Action | 문제 해소 또는 위험 완화 조치 |
| Decision | 회의록·분석·원본 증빙 | 논의된 선택지와 근거 |
| Schedule Update | Analysis | 해당 Revision 및 Data Date에 대한 검토 |
| Analysis | Issue · Risk | 확인된 문제와 불확실성의 분류 |
| Delay Analysis → Recovery Plan | Recovery Plan → Action | 지연 검토에서 회복 대안, 이행 조치로 추적 |
| Project | Milestone · Lessons Learned | 달성 기준과 재사용할 교훈 |
| Knowledge | Technical Reference | 해석의 원자료 |

Activity는 공정표상의 작업이며 source_activity_id로 공식 식별자를 보존한다. Action은 담당자가 수행할 후속 조치다. 미결사항은 상태형 레코드의 진행 상태 목록으로 판정한다. 업무 완료율과 공식 공정 진도는 분모와 출처가 각각 필요하다.

## 운영 대장 사용

[[70 - Databases/Work Register.base]]에서 유형명과 Production 또는 Test가 붙은 View를 선택한다. All Records에서 소유 영역·프로젝트 ID·유형·상태·담당자·기한·우선순위 열을 확인한다. Closed와 Unknown은 종료와 미분류를 분리한다. Portfolio의 소유 업무는 project_id로 묶고, 본사 지원 목록은 related_project_ids의 참조를 보여 준다. 한 Action에 프로젝트가 둘이어도 원천 파일은 한 행이다. 최근 기록은 파일 수정 시각 순이며 편집 시각과 공식 보고 기준일은 별도다.

## Phase D · 업무 기록 발급과 갱신

Vault 루트에서 Python 3.13 및 설치된 PyYAML을 사용한다. Vault 안에 승인된 JSON 객체·객체 배열 또는 헤더가 있는 UTF-8 CSV를 두고 Vault 상대경로로 지정한다. 필수 키는 key, scope, type, template, environment, title이다. 프로젝트 소유이면 project_id가 추가된다. template에는 위 표의 표시명을 입력한다. key는 동일한 업무 요청에 재사용하는 안정적인 ASCII 문자열이다. 선택 body는 완성된 본문, properties는 상태·담당·기한·근거·링크 등의 객체다. CSV의 properties는 한 셀의 JSON 객체다.

```powershell
$tool = '80 - System/Scripts/work_records.py'
$inputFile = '80 - System/Workflows/Examples/phase-d-requests.json'
python -B $tool create $inputFile
python -B $tool create $inputFile --apply
python -B $tool audit --engine
```

예제는 Phase D 승인 시 사용한 test 요청으로 동일 입력을 재실행하면 existing이 된다. 프로젝트 한 곳만 승인된 요청에는 `--project PRJ-0001`을 붙이고 그 프로젝트 입력만 전달한다. 기본 모드는 Dry Run이다. 실제 생성 시 Windows 파일 잠금 하나로 업무 ID의 조회·예약·게시를 직렬화한다. 신규 업무 ID는 이 입력 경로로 발급한다. Core Templates는 작성 초안, Knap은 스테이징 본문에 사용한다. 수기로 ID를 선점하지 않는다.

- 기존 Phase B/C 원천 노트·보관 노트의 ID와 `80 - System/Issuance` 예약 영수증의 최대 번호를 함께 읽는다. 영수증은 입력 해시·ID·경로·원본 생성 해시·완료 상태만 저장한다. 프로젝트 ID는 기존 생성기의 별도 PRJ-NNNN 이름 공간을 유지한다.
- 전체 배치를 먼저 검증한다. 쓰기 전 키·프로젝트·유형·상태·날짜·출력 경로·링크·기존 제목을 점검한다. 동일 폴더·제목은 중복 후보로 중단한다. 의미가 비슷하지만 제목이 다른 업무는 원 회의와 관련 기록을 사람이 대조한다.
- 영수증 예약 → 같은 볼륨에 완전한 파일 준비 → 기존 파일을 덮어쓰지 않는 게시 → 해시·Properties 재확인 → 완료 영수증 순서다. 중단 시 같은 요청을 재실행한다. 기존 편집은 보존한다. 누락·이동된 완료 원본 또는 입력·부분 파일 충돌은 백업과 비교한다.
- Task·Action·Issue·Risk·Decision·Milestone의 상태 변경은 원천 노트 한 곳에서 수행한다. 변경 전 status와 해시, 전환 근거를 확인하고 승인된 status·owner·due·updated만 갱신한다. Meeting은 상태 비대상이다. 담당자·기한이 철회되면 근거를 남기고 선택 키를 제거한다. `create`는 기존 사용자 편집을 갱신하는 명령으로 사용하지 않는다.
- 기한·상태 변경 뒤 해당 Base와 Dashboard를 조회한다. 미정의 상태나 가져온 자료의 잘못된 타입은 audit에서 FAIL로 보고하고 원본을 보존한다.
