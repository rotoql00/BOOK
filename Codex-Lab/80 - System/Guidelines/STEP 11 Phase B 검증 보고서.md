# STEP 11 Phase B 검증 보고서

2026-12-09 · Codex-Lab · Hybrid Multi-Project Architecture (Option C)

## 구축 결과

개인과 본사 기록을 소유 영역별로 보관하고, 프로젝트에는 ID별 워크스페이스를 적용했다. Portfolio는 시범과 운영 대장을 나눠 조회한다. Vault 안에서 Phase A 문서를 찾지 못해 사용자 요청에 명시된 Option C와 폴더·메타데이터 요구사항을 구현 기준으로 삼았다.

| 항목 | 판정 | 근거 |
|---|---|---|
| A. 구조와 경로 | PASS | 운영 폴더 12개, 지정된 개인·본사·시스템 하위 폴더, 프로젝트별 대표 노트·Dashboard·Records 및 4개 선택 모듈. 최종 Dry Run에서 프로젝트별 9개 대상이 모두 기존 항목으로 확인됐다. |
| A. 기존 파일의 해시 | WARNING | 사전 27개 중 26개 SHA-256 일치. 기존 노트와 테스트 자료, 루트 AGENTS.md 일치. 대시보드를 여는 과정에서 Obsidian이 .obsidian/workspace.json을 자동 갱신했다. 설정을 직접 편집하지 않았다. |
| B. 메타데이터 | PASS | 관리 레코드 8건의 고유 ID, 범위, 상태, 날짜 형식, 프로젝트 소유 및 관련 프로젝트 링크를 검사했다. Dashboard 2개의 조회 속성을 확인했다. |
| C. 자동화 | PASS | Windows PowerShell 및 Node.js v26.14.0에서 Dry Run, 프로젝트 2개 신규 생성, 동일 입력 재실행, 다른 이름의 동일 ID 거부, 잘못된 ID와 Windows 예약 이름 거부를 실행했다. 최종 코드의 격리 테스트로 동시 실행, 기존 파일 충돌, 보관 ID, 경로 이탈 모듈과 부분 복구를 확인했다. |
| D. Bases CLI 엔진 | PASS | Obsidian 1.15.1에서 Portfolio 시범 2건과 운영 0건, Task 시범 6건과 운영 0건, 개인·본사 시범 각 1건과 운영 각 0건, 프로젝트별 2건을 실제 조회했다. |
| D. 화면 렌더링 | PASS | Global Home과 개인·본사·프로젝트 2개·Portfolio의 실제 앱 화면을 캡처해 확인했다. 프로젝트 Dashboard는 본인 프로젝트 2건만 표시했다. Portfolio는 시범 프로젝트 2건, 운영 프로젝트 0건, 통합 시범 업무 6건을 표시했다. |
| D. 문서 및 View 참조 | PASS | 신규 Wikilink 대상과 임베드 View를 대조했다. CLI unresolved에는 신규 링크가 남지 않았다. 기존 문서의 미해결 링크는 보존했다. |
| E. 지침 인식 | PASS | 현재 세션에 공급된 루트 지침과 디스크의 AGENTS.md를 확인했다. Global Revision 2.1 및 Obsidian Reference를 읽고 적용했다. 하위 AGENTS.md는 생성하지 않았다. |
| E. 하위 Codex 세션 | UNVERIFIED | 별도의 프로젝트 작업 디렉터리에서 새 Codex 세션을 시작하는 검증은 수행하지 않았다. 재현 절차를 개정 초안에 기록했다. |
| 운영 승인 및 실제 운영 데이터 | UNVERIFIED | 가상 데이터만 허용된 이번 단계에서 실제 운영 자료의 유입 검증은 수행하지 않았다. 시험 데이터와 기존 Knap-Test·Integration-Test가 운영 결과에서 제외되는 것은 확인했다. |
| 미정의 상태의 실제 데이터 행 | UNVERIFIED | 상태 허용 목록과 미분류 분기를 확인했다. 시범 데이터는 모두 표준 상태를 사용하므로 미정의 상태의 실제 조회 행은 검증하지 않았다. |

## 표준 및 실행 기준

- [[Properties Dictionary]]는 관리 기록의 공통 필수 5개와 유형별 속성, 타입, 빈값, 소유 영역 및 조회 경로를 정의한다. 일반 지식 노트는 등록할 때 공통 속성을 적용한다.
- [[Document Types]]는 17개 문서 유형과 Prefix를 정의한다. [[Status Dictionary]]는 상태형 유형의 진행·종료 상태를 정의한다. [[Tags Convention]]은 주제 태그를 정의한다.
- [[ID and Naming Convention]]은 PRJ-NNNN 폴더명, PER·COR·SHR 소유 Prefix, 공식 업무 원본 식별자와 발급 이력 보존을 정의한다.
- Workspace Rules.json은 유형, 모듈, Prefix 및 상태의 권위 있는 열거값이다. Markdown 표와 Bases 상태식은 기준을 개정할 때 함께 갱신하고 조회를 재검증한다.
- [[Project Workspace Template]]은 대표 노트와 Dashboard 템플릿, Records 및 선택 모듈을 정의한다. [[Project Creation Workflow]]에 실행 명령과 Dry Run, 예외 복구 절차가 있다. Node.js는 현재 설치된 환경에서 추가 패키지 없이 배타적 파일 생성과 경로 검사에 필요한 API를 제공한다.
- [[Codex-Lab 운영 AGENTS 개정 초안]]에 운영 전환, 프로젝트 경계 및 지침 탐색 확인 절차를 기록했다.

## 조회 결과와 날짜 기준

| 환경 및 범위 | 프로젝트 | 업무 |
|---|---:|---:|
| 시범 통합 | 2 | 6 |
| PRJ-0001 시범 | 1 | 2 |
| PRJ-0002 시범 | 1 | 2 |
| 개인 시범 | 해당 없음 | 1 |
| 본사 시범 | 해당 없음 | 1 |
| 운영 통합 | 0 | 0 |

본사 COR-ACN-0001은 corporate 소유이고 related_project_ids로 PRJ-0001과 PRJ-0002를 참조한다. 두 프로젝트 대시보드의 소유 업무 집계에서 제외됐다. 2026-12-09 조회에서 기한 없음 2건, 당일 1건, 기한 초과 1건, 예정 1건, 종료 1건이 반환됐다. 종료된 Issue의 과거 기한은 종료로 표시됐다. 당일과 기한 초과는 앱의 로컬 날짜 기준으로 변한다.

검증 도구는 Obsidian CLI의 base:query, unresolved, open, dev:screenshot과 Node 파일 API를 사용했다. dev:eval은 설치된 CLI에서 사용할 수 없어 실제 화면 캡처를 확인했다. 캡처와 격리 테스트 자료는 검증 후 정리했다. Obsidian Bases의 임베드 컨텍스트는 공식 문법을 참고했다. [Obsidian Bases syntax](https://obsidian.md/help/bases/syntax)

## Phase C 계획

1. 프로젝트 작업 디렉터리에서 별도 Codex 세션으로 지침 상속을 검증한다.
2. 운영 저장 경로, 소유권, 자료 반입 승인 및 공식 원본 참조 정책을 확정한다.
3. 대표 모듈의 업무 템플릿, 문서 번호를 동시 발급할 수 있는 대장, 프로젝트 종료·보관 체크리스트를 구체화한다.
4. 상태 미분류와 잘못된 날짜를 점검하는 검증 View를 추가하고 승인 후 운영 View의 양성 사례를 시험한다.

## 최종 폴더 트리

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

## 생성 파일 33개

- `00 - Home/Global Home.md`
- `00 - Home/Portfolio Dashboard.md`
- `10 - Personal/Personal Dashboard.md`
- `10 - Personal/Records/PER-TSK-0001 - Read sample Obsidian guide.md`
- `20 - Corporate/Corporate Dashboard.md`
- `20 - Corporate/Records/COR-ACN-0001 - Coordinate sample reporting.md`
- `30 - Projects/PRJ-0001/.project-created`
- `30 - Projects/PRJ-0001/.project-creation.json`
- `30 - Projects/PRJ-0001/PRJ-0001 - Dashboard.md`
- `30 - Projects/PRJ-0001/PRJ-0001 - Project.md`
- `30 - Projects/PRJ-0001/Records/PRJ-0001-ACN-0001 - Review sample test plan.md`
- `30 - Projects/PRJ-0001/Records/PRJ-0001-TSK-0001 - Check sample equipment list.md`
- `30 - Projects/PRJ-0002/.project-created`
- `30 - Projects/PRJ-0002/.project-creation.json`
- `30 - Projects/PRJ-0002/PRJ-0002 - Dashboard.md`
- `30 - Projects/PRJ-0002/PRJ-0002 - Project.md`
- `30 - Projects/PRJ-0002/Records/PRJ-0002-ISS-0001 - Review sample logic gap.md`
- `30 - Projects/PRJ-0002/Records/PRJ-0002-TSK-0001 - Draft sample progress note.md`
- `70 - Databases/Project Register.base`
- `70 - Databases/Task Register.base`
- `80 - System/Guidelines/Codex-Lab 운영 AGENTS 개정 초안.md`
- `80 - System/Guidelines/STEP 11 Phase B 검증 보고서.md`
- `80 - System/Schemas/Document Types.md`
- `80 - System/Schemas/ID and Naming Convention.md`
- `80 - System/Schemas/Properties Dictionary.md`
- `80 - System/Schemas/Status Dictionary.md`
- `80 - System/Schemas/Tags Convention.md`
- `80 - System/Schemas/Workspace Rules.json`
- `80 - System/Scripts/Create-Project.mjs`
- `80 - System/Templates/Project Dashboard.md`
- `80 - System/Templates/Project Workspace Template.md`
- `80 - System/Templates/Project.md`
- `80 - System/Workflows/Project Creation Workflow.md`

기존 파일에 대한 직접 수정은 없었다. Obsidian 앱이 작업공간 상태 파일을 갱신했다.
