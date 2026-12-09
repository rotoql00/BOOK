# STEP 11 Phase C 검증 보고서

2026-12-09 · Codex-Lab · Option C / Hybrid Multi-Project · 로컬 기준일 2026-12-09 (Asia/Seoul)

## 1. Executive Summary

개인·본사·두 프로젝트의 소유 기록을 분리하고 Portfolio에서 프로젝트별 기록을 합산할 수 있게 했다. PRJ-0001의 11건과 PRJ-0002의 8건이 통합 19건과 일치했다. 본사 Action 한 건은 각 프로젝트의 지원 표에 표시된다. 개인 1건, 본사 3건, 공통 2건을 포함한 전체 업무·지식 대장은 25건이다. 프로젝트 대표 노트 2건은 별도 대장에서 관리한다.

| 구축 범위 | 실제 결과 |
|---|---|
| 11-07 템플릿 | 업무 서식 23종. 기존 유형 17종과 Prefix 유지 |
| 11-08 업무 Dashboard | 기존 6개 확장, 시범 전용 화면 1개 추가 |
| 11-09 Portfolio | 프로젝트 상태·미결 업무·기한·공정 및 보고 기준일·최근 편집 조회 |
| 11-10 Bases와 MOC | 업무용 Base 3개와 격리 검증 Base 1개, 주제 MOC 9개 |
| 검증 | CLI 128개 View, 앱 Dashboard 임베드 79개, 등록 ID 27개 |

운영 진입점은 [[00 - Home/Global Home|Global Home]], 시범 진입점은 [[00 - Home/Test Dashboard|시범 Dashboard]]다. 아래 표의 건수는 검증 시점의 스냅샷이다. 실제 Dashboard의 표는 Bases로 매번 조회한다.

## 2. 최종 Folder Tree

기존 디렉터리를 활용했다. 두 프로젝트의 선택 모듈 구성은 Phase B와 동일하다.

```text
Codex-Lab/
├── .obsidian/
├── 00 - Home/
├── 01 - Inbox/
├── 10 - Personal/
│   ├── Learning/
│   ├── Personal Projects/
│   └── Records/
├── 20 - Corporate/
│   ├── Initiatives/
│   ├── Records/
│   └── Standards/
├── 30 - Projects/
│   ├── PRJ-0001/
│   │   ├── Commissioning/
│   │   ├── Construction/
│   │   ├── Engineering/
│   │   ├── Project Controls/
│   │   └── Records/
│   └── PRJ-0002/
│       ├── Delay & Recovery/
│       ├── Project Controls/
│       ├── Records/
│       ├── Reporting/
│       └── Schedule & Progress/
├── 40 - Knowledge/
├── 50 - Resources/
├── 60 - MOC/
├── 70 - Databases/
├── 80 - System/
│   ├── Guidelines/
│   ├── Schemas/
│   ├── Scripts/
│   ├── Templates/
│   └── Workflows/
├── 90 - Archive/
├── 99 - Attachments/
├── Integration-Test/
│   ├── 01 - Data/
│   ├── 02 - Templates/
│   ├── 03 - Activities/
│   ├── 04 - Bases/
│   ├── 05 - Canvas/
│   ├── 06 - Knowledge/
│   └── 07 - Reports/
└── Knap-Test/
    └── Output/
```

## 3. Templates 구축 범위

| 분류 | 수 | 서식 |
|---|---:|---|
| 일반 업무 | 6 | Task · Meeting Minutes · Action Item · Issue · Risk · Decision |
| 프로젝트 관리 | 6 | Milestone · Activity · Analysis Report · Weekly Report · Monthly Report · Lessons Learned |
| Project Controls | 5 | Schedule Update Record · Schedule Health Check · Delay Analysis · Recovery Plan · Commissioning Record |
| 지식관리·개발 | 6 | Knowledge Note · Technical Reference · Code Snippet · Workflow · Standard · Checklist |

업무 서식은 `80 - System/Templates`에 있다. 기존 Project Dashboard 생성 서식에는 프로젝트 컨텍스트 표를, Project Workspace Template에는 유형별 모듈 선택표를 추가했다. 업무 서식은 ID 발급, 소유 영역 확인, 날짜 및 제목 치환 후 등록한다. 자유 형식 Knowledge Note는 본문만 사용할 수 있다. Core Templates 폴더가 미설정인 현재 환경에서는 [[80 - System/Workflows/Record Authoring Guide|기록 작성 가이드]]의 복사·치환 절차를 사용한다.

## 4. Document Type과 Template 매핑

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

공통 신규 키는 선택 텍스트 `record_kind`, 날짜 `data_date`와 `report_date`다. 상태값은 Workspace Rules.json의 기존 유형별 열거값을 적용한다. 분석·보고의 승인 및 발행 상태는 본문에서 기록한다. Schedule Update는 공식 원본 식별자·Revision·Data Date와 분석 링크를 보관한다. Health Check는 승인 기준·참고 기준·분모·예외를 기록한다. Delay/Recovery는 Fragnet·예상 효과·잔여 지연·승인을 구분하고, Commissioning은 프로젝트 승인 Level과 수락 기준을 확인한다. 공식 CPM 계산과 원본은 P6/OPC 소관이다.

## 5. Bases 및 View 목록

| Base | View 수 | 용도 |
|---|---:|---|
| [[70 - Databases/Project Register.base]] | 6 | 대표 노트의 ID·정규 경로·상태별 목록 |
| [[70 - Databases/Task Register.base]] | 9 | 기존 task·action·issue 합산 정의와 기한 판정 유지, ID·담당자·우선순위 확인 |
| [[70 - Databases/Work Register.base]] | 107 | 전체 업무와 지식, 유형별 대장 및 Dashboard 공용 표 |
| [[80 - System/Guidelines/Phase C Lifecycle Verification.base]] | 6 | 현재 원천 기록을 읽는 종료·미분류 가상 입력 전용 |

유형마다 Base 파일을 복제할 때 발생하는 경로·ID·상태식의 중복을 줄이기 위해 업무 유형들을 공통 Base의 View로 구성했다. 명칭과 실제 건수는 10절에 모두 기재했다. 개인·본사·프로젝트·공통 지식의 허용 폴더와 소유 범위 및 ID를 함께 검사한다. 프로젝트 소유 업무는 project_id, 본사 지원 업무는 related_project_ids를 사용한다. 템플릿과 기존 시험 폴더는 후보 경로 밖이다.

## 6. Dashboard별 구현 기능

| Dashboard | 주요 조회 | 앱에서 확인한 임베드 |
|---|---|---:|
| [[00 - Home/Global Home\|Global Home]] | 개인·본사·Portfolio·MOC·시스템 진입, 오늘·이번 주·미결·초과·공통 지식 | 5 |
| [[10 - Personal/Personal Dashboard\|Personal Dashboard]] | 개인 업무, 학습·자기계발, 기술 프로젝트, 미완료·기한 초과·최근 기록 | 6 |
| [[20 - Corporate/Corporate Dashboard\|Corporate Dashboard]] | 본사 업무, 회의·조치, 문제·위험·결정, 프로젝트 지원 및 Portfolio 진입 | 6 |
| [[00 - Home/Portfolio Dashboard\|Portfolio Dashboard]] | 프로젝트 상태, 소유 업무와 미결 현황, 기준일, 최근 편집 | 11 |
| [[30 - Projects/PRJ-0001/PRJ-0001 - Dashboard\|PRJ-0001 - Dashboard]] | 프로젝트별 Milestone·Task·회의·Action·Issue·Risk·Decision·Activity·공정·보고·시운전·지식과 별도 본사 지원 | 17 |
| [[30 - Projects/PRJ-0002/PRJ-0002 - Dashboard\|PRJ-0002 - Dashboard]] | 프로젝트별 Milestone·Task·회의·Action·Issue·Risk·Decision·Activity·공정·보고·시운전·지식과 별도 본사 지원 | 17 |
| [[00 - Home/Test Dashboard\|Test Dashboard]] | 시범 프로젝트·전체 Task·개인·본사·Portfolio·공유 지식 | 17 |

CLI open 후 실제 활성 편집기의 각 임베드 위치로 스크롤했다. Bases가 숫자를 표시할 때까지 기다려 79개 표의 DOM 결과 건수를 원천 행 또는 독립 View와 대조했다. 별도 픽셀 캡처에는 이전 Portfolio 화면이 남아 있어 현재 화면의 시각적 완성도 판정에서 제외했다.

## 7. MOC 구성

| 진입점 | 등록 기준 | 운영 조회 태그 |
|---|---|---|
| [[60 - MOC/Project Controls MOC\|Project Controls]] | 분석 질문, 입력 기준일과 재사용 조건이 있는 지식을 등록한다. | `project-controls` |
| [[60 - MOC/Primavera P6 & OPC MOC\|Primavera P6 & OPC]] | 제품·버전, Calendar, 계산 옵션의 영향을 설명하는 자료를 연결한다. | `primavera` |
| [[60 - MOC/Construction Management MOC\|Construction Management]] | 공종·작업단계와 적용 제약을 명시한 기록을 연결한다. | `construction` |
| [[60 - MOC/Data Center MOC\|Data Center]] | 시스템·공종 경계, 적용 단계, 확인 근거를 갖춘 자료를 연결한다. | `data-center` |
| [[60 - MOC/Commissioning MOC\|Commissioning]] | 프로젝트별 Level과 승인 기준이 식별되는 내용을 연결한다. | `commissioning` |
| [[60 - MOC/Software Development MOC\|Software Development]] | 언어·의존성·실행 조건과 검증 방법을 확인할 수 있는 기록을 연결한다. | `software` |
| [[60 - MOC/Database & SQL MOC\|Database & SQL]] | 엔진 및 버전과 입력·출력 조건을 구분한 자료를 연결한다. | `database` |
| [[60 - MOC/AI & Automation MOC\|AI & Automation]] | 도구의 권한, 사람이 확인할 단계, 재실행 조건이 드러나는 자료를 연결한다. | `automation` |
| [[60 - MOC/Tools & Platforms MOC\|Tools & Platforms]] | 제품·버전, 적용 범위와 원문 출처가 확인되는 자료를 연결한다. | `tools` |

각 MOC는 실제 작성 서식과 인접 MOC로 연결된다. 등록할 지식이 생기면 주제 태그가 일치하는 운영 View에 표시된다. 표의 scope, type, project_id, source로 공통 지식, 외부 참고자료, 프로젝트별 적용을 구분한다. 현재 9개 주제의 운영 결과는 모두 0건이다.

## 8. 프로젝트 유형별 모듈 정의

공통 필수 구조는 대표 노트·Dashboard·Records다. 모듈 선택은 프로젝트 생성 입력에서 명시한다. 상세 기준은 [[80 - System/Templates/Project Workspace Template|Project Workspace Template]]에 있다.

| 유형 | 선택 후보 | 적용 기준 |
|---|---|---|
| General Project | Contract & Scope, Reporting | 계약 경계와 정기 보고가 필요한 경우 |
| Project Controls | Project Controls, Schedule & Progress, Delay & Recovery, Reporting | 일정 갱신·비교, 지연 분석 및 회복안 관리 |
| Data Center | Engineering, Procurement, Construction, Commissioning | 설계·조달·시공 인터페이스와 시운전 인계 |
| Commissioning | Commissioning, Systems & Testing, Turnover | 시스템 시험 증빙과 인도 조건 추적 |
| Software Development | Requirements & Design, Releases | 요구사항 추적과 릴리스 단위 인계 |
| Research & Consulting | Research & Analysis, Reporting | 조사 근거 및 자문 결과 제출 |

## 9. 가상 업무 시나리오

| 소유 영역 | 재사용 및 추가한 기록 |
|---|---|
| Personal | 기존 PER-TSK-0001에 학습 태그와 지식 근거를 연결했다. 개인 업무와 기술 학습이 같은 Task다. |
| Corporate | 모의 보고 회의에서 기존 COR-ACN-0001을 연결하고 공통 보고 항목을 proposed Decision으로 기록했다. |
| PRJ-0001 | 가상 공정회의 → 발생 Issue·잠재 Risk·기존 검토 Action·제안 Decision. U01 Update → 영향 분석 → Issue/Risk. 시험 게이트, 시운전 준비 기록, 교훈 후보를 연결했다. |
| PRJ-0002 | 기존 해소 Issue와 보고 Task를 재사용했다. 가상 논리 점검 → 지연 분석 → 회복 대안 → 후속 Action을 연결하고 주간 보고에서 분석 결과를 참조했다. 모의 Activity에는 원본 작업 식별자를 별도로 기록했다. |
| Shared | 기준일 개념을 설명하는 지식 노트와 가상 용어 자료를 연결했다. |

가상 업무·지식 노트 19건을 추가하고 기존 6건을 재사용했다. 신규 업무의 미확정 담당·기한은 생략했다. 승인되지 않은 Decision의 상태는 proposed다.

## 10. 실제 Bases 조회 건수

Obsidian CLI의 `base:query`를 4개 Base의 모든 View에 실행했다. 아래 숫자는 파일별 행 수이며 같은 파일이 서로 다른 목적의 View에 반복 표시될 수 있다. 전체 업무·프로젝트 소유·유형별 대장·미결/종료 등 21개 핵심 View는 원천 Properties에서 독립적으로 뽑은 ID 집합과 같았다.

### Project Register

| View 이름 (환경 접미사) | Test | Production |
|---|---:|---:|
| Portfolio | 2 | 0 |
| Active | 2 | 0 |
| Closed | 0 | 0 |


### Task Register

| View 이름 (환경 접미사) | Test | Production |
|---|---:|---:|
| Personal | 1 | 0 |
| Corporate | 1 | 0 |

| 독립 실행 View | CLI 행 수 |
|---|---:|
| Test | 8 |
| Production | 0 |
| Dashboard Context | 0 |
| PRJ-0001 Test | 3 |
| PRJ-0002 Test | 3 |

### Work Register

| View 이름 (환경 접미사) | Test | Production |
|---|---:|---:|
| Task | 3 | 0 |
| Meeting | 2 | 0 |
| Action | 3 | 0 |
| Issue | 2 | 0 |
| Risk | 1 | 0 |
| Decision | 2 | 0 |
| Milestone | 1 | 0 |
| Activity | 1 | 0 |
| Analysis | 4 | 0 |
| Report | 3 | 0 |
| Knowledge | 2 | 0 |
| Reference | 1 | 0 |
| Lessons Learned | 1 | 0 |
| All Records | 25 | 0 |
| Today | 1 | 0 |
| This Week | 3 | 0 |
| Open | 12 | 0 |
| Overdue | 1 | 0 |
| Closed | 1 | 0 |
| Unknown | 0 | 0 |
| Personal Tasks | 1 | 0 |
| Personal Overdue | 0 | 0 |
| Personal Learning | 1 | 0 |
| Personal Engineering | 0 | 0 |
| Personal Recent | 1 | 0 |
| Corporate Meetings and Actions | 2 | 0 |
| Corporate Issues | 0 | 0 |
| Corporate Risks | 0 | 0 |
| Corporate Decisions | 1 | 0 |
| Corporate Support | 1 | 0 |
| Shared Knowledge | 2 | 0 |
| Portfolio Records | 19 | 0 |
| Portfolio Milestones | 1 | 0 |
| Portfolio Tasks | 2 | 0 |
| Portfolio Actions | 2 | 0 |
| Portfolio Issues and Risks | 2 | 0 |
| Portfolio Overdue | 1 | 0 |
| Portfolio Dates | 3 | 0 |
| Portfolio Recent | 19 | 0 |

| 독립 실행 View | CLI 행 수 |
|---|---:|
| Project Milestones | 0 |
| Project Tasks | 0 |
| Project Meetings | 0 |
| Project Actions | 0 |
| Project Issues | 0 |
| Project Risks | 0 |
| Project Decisions | 0 |
| Project Activities | 0 |
| Project Schedule Updates | 0 |
| Project Schedule Analyses | 0 |
| Project Reports | 0 |
| Project Commissioning | 0 |
| Project Technical Resources | 0 |
| Project Lessons Learned | 0 |
| Project Corporate Support | 0 |
| Project Shared References | 0 |
| PRJ-0001 Owned Test | 11 |
| PRJ-0001 Support Test | 1 |
| PRJ-0002 Owned Test | 8 |
| PRJ-0002 Support Test | 1 |
| Project Controls Library Production | 0 |
| Primavera P6 & OPC Library Production | 0 |
| Construction Management Library Production | 0 |
| Data Center Library Production | 0 |
| Commissioning Library Production | 0 |
| Software Development Library Production | 0 |
| Database & SQL Library Production | 0 |
| AI & Automation Library Production | 0 |
| Tools & Platforms Library Production | 0 |

### Phase C Lifecycle Verification

| 독립 실행 View | CLI 행 수 |
|---|---:|
| Source Project | 1 |
| Simulated Active | 0 |
| Simulated Closed | 1 |
| Outstanding at Closure | 6 |
| Lessons at Closure | 1 |
| Unknown Work and Task | 1 |

프로젝트 컨텍스트 View는 Base 단독 실행에서 호스트 Dashboard가 없어 0건이다. 프로젝트별 앱 임베드 결과는 아래와 같다. 같은 명령으로 조회할 때는 `obsidian vault="Codex-Lab" base:query "path=70 - Databases/Work Register.base" "view=Portfolio Records Test" format=json`을 사용한다.

## 11. 프로젝트별 독립 조회 결과

| 앱 임베드 · test | PRJ-0001 | PRJ-0002 |
|---|---:|---:|
| Dashboard Context | 3 | 3 |
| Project Milestones | 1 | 0 |
| Project Tasks | 1 | 1 |
| Project Meetings | 1 | 0 |
| Project Actions | 1 | 1 |
| Project Issues | 1 | 1 |
| Project Risks | 1 | 0 |
| Project Decisions | 1 | 0 |
| Project Activities | 0 | 1 |
| Project Schedule Updates | 1 | 0 |
| Project Schedule Analyses | 1 | 3 |
| Project Reports | 2 | 1 |
| Project Commissioning | 1 | 0 |
| Project Technical Resources | 0 | 0 |
| Project Lessons Learned | 1 | 0 |
| Project Corporate Support | 1 | 1 |
| Project Shared References | 0 | 0 |

전체 소유 기록은 11건과 8건이다. 보고서 안에 Schedule Update·Commissioning이 포함되므로 위 표의 세부 행을 단순 합산하면 중복된다. 본사 지원 표는 두 곳 모두 COR-ACN-0001 한 건을 가리킨다.

## 12. Portfolio 통합 조회 결과

프로젝트 대표 노트는 2건이며 둘 다 planned다. 프로젝트 소유 기록 19건 중 미결 Task 2건, Open Action 2건, 미결 Issue·Risk 2건, 주요 Milestone 1건, 기한 초과 1건이 조회됐다. 최근 편집은 19건을 프로젝트별로 묶어 파일 수정시각 역순으로 조회한다.

공정·보고 기준일 View는 PRJ-0001-RPT-0001과 PRJ-0002-ANL-0001의 data_date, PRJ-0002-RPT-0001의 report_date를 반환했다. 세 값은 모두 2026-12-09다. 공식 진도율 또는 프로젝트 간 평균 진도율을 산출하지 않았다.

## 13. 운영·테스트 분리와 기한 경계

Production 이름을 가진 54개 View의 실제 반환 행은 모두 0건이었다. test 조회의 고유 ID는 업무·지식 25개 및 프로젝트 2개다. 운영 페이지 네 곳의 모든 표가 0건을 표시했다. 프로젝트 두 곳의 Dashboard는 자체 environment=test 컨텍스트로 조회했다.

| Task Register · Test (총 8건) | 건수 | 확인 예시 |
|---|---:|---|
| 기한 없음 | 4 | COR-ACN-0001 |
| 당일 | 1 | PRJ-0001-ACN-0001 |
| 기한 초과 | 1 | PRJ-0001-TSK-0001 |
| 예정 | 1 | PER-TSK-0001 |
| 종료 | 1 | 과거 기한의 PRJ-0002-ISS-0001이 closed로 종료 처리됨 |

미정의 상태는 격리 입력에서 같은 기한 판정식에 과거 기한을 가진 Task를 넣어 ‘상태 미분류’를 확인했다. 업무 원천에는 표준 상태만 있다. 금주는 ISO 주차(월~일), 당일·초과는 앱의 로컬 날짜 기준이다.

## 14. 문서 간 링크 및 ID

등록 레코드 27건의 ID, 필수 키, 유형별 Prefix, 적용 상태, 날짜 및 목록 타입을 검사했다. 중복 ID 0건이다. Phase C 산출물의 링크 233개와 그중 Base View 참조 96개를 대조했다(이 보고서 작성 직전, 코드 예문 제외). 필수 관계 14종은 실제 방향성 연결 15개로 확인했다. Decision 근거는 분석 또는 회의 원천에 연결되며 Issue·Risk는 동일한 시범 완화 Action을 재사용한다. CLI unresolved verbose의 기존 대상·참조 횟수·출발 파일 34개 행이 전후 동일했다.

## 15. 프로젝트 종료 및 Archive 검증

읽기 전용 가상 입력에서 PRJ-0001의 상태를 closed로 투영했다. 실제 대표 노트의 상태는 planned이고 경로는 `30 - Projects/PRJ-0001/PRJ-0001 - Project.md`다. 활성 필터 0건, 종료 필터 1건, ID와 경로 동일, 미결 업무 6건, 교훈 후보 1건을 확인했다. 실제 대표 노트의 이정표·교훈 링크도 해석됐다. 검증 Base의 두 번째 가상 입력에서는 기존 open Task를 미정의 상태로 투영해 Work·Task 양쪽 판정식을 확인했다. 가상 값은 검증 Base에서만 사용한다. 물리적 이동과 실제 종료는 실행하지 않았다.

## 16. 기존 파일 변경 및 무결성

변경 전 기존 파일 60개를 SHA-256으로 기록했다. 의도한 편집 13개, 앱 상태 자동 갱신 1개, 나머지 46개는 해시가 같았다. 보고서 포함 신규 파일은 56개다. 기존 파일 삭제 0개, 신규 프로젝트 폴더 0개다.

| 기존 파일 | 편집 근거 |
|---|---|
| 00 - Home/Global Home.md, Portfolio Dashboard.md | 운영 진입점과 통합 조회, 시범 표 분리 |
| 10 - Personal/Personal Dashboard.md, 20 - Corporate/Corporate Dashboard.md | 영역별 운영 조회 |
| PRJ-0001 및 PRJ-0002의 Dashboard.md 2개 | 호스트별 소유 기록·본사 지원·기술자료 |
| PRJ-0001 - Project.md | 이정표·교훈 후보 연결 |
| PER-TSK-0001 - Read sample Obsidian guide.md | 기존 개인 Task에 학습 태그·근거 연결 |
| Project Register.base, Task Register.base | 상태별 프로젝트 조회, 기존 업무 대장의 ID·속성 확인 |
| Properties Dictionary.md | 공통 지식 경로·특화 유형·기준일 정의 |
| Project Dashboard.md, Project Workspace Template.md | 향후 생성될 화면 및 6개 유형의 선택 기준 |

프로젝트 생성 스크립트, 발급 manifest·완료 마커, 기존 Phase B 보고서, 운영 AGENTS 초안, 루트 AGENTS 및 기존 Integration-Test·Knap-Test 파일 18개는 해시가 같았다. 두 프로젝트의 실제 생성기 Dry Run은 각각 existing 9개, pending 0개다. 입력 manifest와 현행 생성기의 서식 치환 방식으로 복원한 Dashboard 내용이 두 실제 Dashboard와 일치했다. Phase B에서 확인한 동시 실행·잠금 시험은 반복하지 않았다. `.obsidian/workspace.json`은 CLI가 앱에서 페이지를 열고 이동하는 과정에서 자동 갱신됐다. 나머지 설정 파일의 해시는 동일하다.

가상 기록은 테스트 요청과 Phase B 기록을 사용해 작성했다. 외부 자료, 패키지 설치, Sync·Publish 및 업무 Vault 접근은 수행하지 않았다. 주요 도구는 Windows PowerShell 5.1, Obsidian CLI·Bases·앱 DOM, Node.js 생성기 Dry Run이다. Global Revision 2.1, Vault AGENTS, obsidian.md, project-controls.md와 Obsidian Markdown·Bases·CLI 스킬을 적용했다.

## 17. 판정

| 판정 | 대상 및 근거 |
|---|---|
| PASS | 23종 서식의 스키마·상태·변수 및 메모리상 제목/날짜 치환, ID 27개, 관계 및 링크, 128개 엔진 조회, Dashboard 앱 표 79개, 종료·미분류 가상 검증 |
| PASS | 생산/시범 분리, 프로젝트 소유 집합 11 + 8 = 19, 지원 Action 단일 원천, 기존 보호 파일 해시 및 생성기 Dry Run |
| WARNING | 앱이 workspace.json을 갱신했다. Core Templates는 폴더 미설정으로 template:read resolve 명령이 거부됐다. |
| UNVERIFIED | Core Templates의 실제 앱 삽입, 현행 화면 전체의 픽셀·잘림 검수, 실운영 데이터 양성 사례 및 공식 공정계산 |
| FAIL | 검증에 포함한 데이터·조회·링크 대조에서 실패 0건 |

## 18. 네이티브 기능의 한계 및 별도 구현 후보

Bases의 테이블·필터·그룹·정렬은 이번 요구 범위의 탐색과 원천 노트 연결을 제공한다. 보고용 KPI 카드·기간별 스냅샷 추세·가중 포트폴리오 그래프는 별도 후보로 둔다. 적용하려면 공식 원천·계산식·기준일·가중치를 먼저 승인해야 한다. 미결 업무 건수는 Task·Action 등의 운영 지표이며 CPM 진도 산출과 구분한다.

## 19. 미결사항

- Core Templates를 메뉴에서 사용할 경우 Phase D에서 템플릿 폴더 지정 여부를 결정하고 실제 삽입을 시험한다. 현재는 작성 가이드의 복사·치환 방식이 가능하다.
- 표시 장치별 열 너비·잘림은 해당 환경의 실제 화면으로 확인한다. 현재 숫자 표시는 앱 DOM까지 검증했다.
- 운영 자료 반입·공식 원본 참조·접근권한은 별도 승인 대상이다. 가상 데이터만 있는 현재 운영 View의 양성 행은 미검증이다.

## 20. Phase D 구축 계획

1. 운영 저장 위치·소유권·문서 발급 담당과 보관 이력 책임자를 승인한다. 운영 AGENTS 초안은 별도 전환 요청에서 검토한다.
2. 승인된 최소 운영 샘플로 생성·조회·지원 연결·종료 조회를 재검증하고 운영·시험 환경의 격리를 확인한다.
3. Core Templates 설정 여부와 등록 시 필수 키 완성 절차, 프로젝트별 공식 기준 및 보고 기준일을 사용자와 확정한다.
4. 업무 유형별 실제 사용 빈도를 확인한 뒤 필요한 View와 KPI 후보를 정리하고 공식 지표의 계산 기준을 검토한다.
