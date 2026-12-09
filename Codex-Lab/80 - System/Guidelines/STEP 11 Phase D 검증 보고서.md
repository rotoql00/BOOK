# STEP 11 Phase D 검증 보고서

2026-12-09 · Codex-Lab · Option C / Hybrid Multi-Project · 현재 활성 환경 **test**

## 1. Executive Summary

업무 기록의 발급·재실행·복구 경로와 읽기 전용 검사를 구축하고, 사용자가 조회에서 인계까지 따라갈 수 있는 운영 문서를 작성했다. 실제 Vault에는 모의 회의 Action과 공개 기술 Reference만 한 건씩 추가했다. 운영 전환 준비물은 마련됐으며, 루트 지침 교체와 production 쓰기는 별도 승인 대상으로 남아 있다.

| 검증 대상 | 결과 |
|---|---|
| 격리 자동화 | 44개 회귀 항목 통과. 23종 서식, 배타 잠금, 부분 게시 복구, Knap, 격리 복원 해시 포함 |
| 실제 업무 기록 | test 업무·지식 27건, 프로젝트 대표 노트 2건. 등록 ID 29개, 중복 0건 |
| Portfolio | PRJ-0001 12건 + PRJ-0002 8건 = 프로젝트 소유 20건. 본사 지원 Action은 고유 1건 |
| 운영·시험 분리 | production View 54개 모두 0건. production 쓰기 차단은 격리 시험에서 확인 |
| 무결성 | 검사 오류 0건. 기존 온보딩·시험 자료의 미해결 링크 34개 행은 WARNING |
| 지침 | 루트와 프로젝트에서 새 Codex 세션 실행. 프로젝트 시작 시 루트 지침 자동 상속을 확인할 수 없어 명시적 전달 절차 검증 |

## 2. Phase B 및 C 활용

| 지표 | Phase C | Phase D | 변경 근거 |
|---|---:|---:|---|
| 문서 유형 / 업무 서식 | 17 / 23 | 17 / 23 | 기존 규칙과 서식 직접 사용 |
| 유형별 관리대장 / MOC | 14 / 9 | 14 / 9 | Tools & Platforms에 시범 자료 링크만 추가 |
| Dashboard / 임베드 | 7 / 79 | 7 / 79 | Global Home의 일반 탐색 링크 추가 |
| Base View 정의 / 운영 View | 128 / 54 | 128 / 54 | 기존 Base 4개 SHA-256 동일 |
| 시범 프로젝트 | 2 | 2 | 기존 PRJ-0001 및 PRJ-0002 유지 |
| 업무·지식 원천 | 25 | 27 | 프로젝트 Action +1, 공통 Reference +1 |
| 프로젝트 소유 업무 | 19 | 20 | PRJ-0001의 후속 조치만 증가 |

Phase B의 스키마·프로젝트 생성기와 Phase C의 문서 매핑·상태·소유권 모델이 기준이다. 생성 manifest와 발급 완료 마커는 보존했다. 실제 두 프로젝트 생성기 Dry Run은 각각 existing 9개, pending 0개였다.

## 3. 구축된 Workflow

| 지원 업무 | 진입 문서 | 사용자에게 남는 결과 |
|---|---|---|
| Project Lifecycle | [[Project Creation Workflow]] | 등록·조회·정보 및 모듈 갱신·종료 승인·미결 인계 |
| Work Record Management | [[Record Authoring Guide]] | ID·목적지·Dry Run, 원천 한 곳에서 상태·담당·기한 변경 |
| Meeting Processing | [[Operations Workflow#회의 처리]] | 원문, 중복 검토, 승인된 기록과 연결 |
| Project Controls | [[Operations Workflow#Project Controls]] | Update·Health·Analysis·Delay·Recovery·Commissioning의 근거 |
| Knowledge Management | [[Operations Workflow#지식 및 Inbox]] | 소유 분류·Knowledge·Reference·MOC 연결 |
| External Knowledge Capture | [[Operations Workflow#외부 기술자료 수집]] | 확인한 URL·서지·수집일·원문과 해석 |
| Batch Generation | [[Operations Workflow#일괄 생성]] | Knap 스테이징·검증·발급·건수·부분 실패 처리 |
| Portfolio Reporting | [[Operations Workflow#Portfolio 보고]] | 환경·기준일·고유 소유 ID 단위의 주간·월간 보고 |

## 4. 신규 및 확장된 자동화

`work_records.py create`는 Vault 안의 JSON/CSV를 입력받아 요청 key·속성·서식·ID·경로를 검사한다. 기본은 Dry Run이다. --apply 시 기존 원천과 보관 기록의 발급 번호 및 신규 예약 영수증을 함께 읽고, Windows 바이트 범위 잠금 안에서 예약·원자적 게시·결과 검증을 수행한다. --project는 해당 단일 소유 프로젝트에 쓰기를 한정한다. ID를 직접 지정하거나 production 환경을 요청하면 생성을 중단한다.

프로젝트 ID는 기존 생성기의 PRJ-NNNN manifest·잠금이 담당한다. 프로젝트 ID 후보는 미발급 이력을 확인해 명시한다. 업무 ID는 다른 형식의 소유 영역·유형 Prefix를 사용한다. 신규 업무의 수동 발급 및 Knap 직접 게시를 중단하는 절차로 경쟁 발급을 방지한다. 기존 프로젝트 생성기의 유일한 기능 변경은 승인 전 production 실제 쓰기 차단이다. test 생성·잠금·충돌 보호 코드는 유지했다.

`audit`는 정적 검사, `audit --engine`은 네이티브 조회와 unresolved 검사, `manifest`는 파일별 SHA-256 목록 및 이전 목록과의 비교를 제공한다. 실행 중인 Obsidian과 Windows의 Python 3.13.17·PyYAML 6.0.4, Node.js, Knap 0.6.0, Defuddle 0.19.13을 사용했다. 패키지 추가 설치는 없었다.

## 5. 업무 기록 생성 기능의 실제 검증 결과

| 층위 | 실행 | 관측 |
|---|---|---|
| 실제 Vault | 2행 Dry Run → apply → 동일 입력 apply | 예정 ID와 실제 ID 일치, 신규 2 → existing 2 |
| 실제 Vault | 읽기 전용 검사·동일 입력 재실행 전후 manifest 비교 | added, missing, changed 각각 0개 |
| 격리 | 23종 실제 서식으로 발급 계획 | 유형·필수키·상태·날짜·제목 치환 후 23건 생성 계획 |
| 격리 | 외부 프로세스가 발급 잠금 보유 중 진입 | 두 번째 프로세스가 발급을 시작하지 못함 |
| 격리 | 예약 후 중단 / 파일 게시 후 완료 표시 전 중단 | 같은 key·같은 ID로 복구. 예약된 제목의 이중 발급 차단 |
| 격리 | 기존 파일 충돌·사용자 편집·상이한 동일 key | 충돌 거부, 편집 보존, 기존 ID 재사용 방지 |
| 격리 | 보관된 0040 이후 신규 계획 | 0041 배정 |
| 격리 | 실제 Knap CSV 2행 및 발급기 CSV→JSON 재실행 | 신규 2건, 기존 Knap 목적지 충돌 거부, 등록 재실행 existing 2 |

신규 영수증에는 입력·생성 바이트의 해시와 ID·경로·완료 상태를 저장한다. 실제 업무 본문은 원천 노트에만 유지한다. 재실행 예제는 `80 - System/Workflows/Examples/phase-d-requests.json`이다.

## 6. 무결성 검사 결과

- YAML·타입·ID·상태·실제 경로·환경·프로젝트 참조·원천 링크와 첨부 오류 0건. 실제 레코드 29건은 모두 test다.
- Dashboard 7개의 Base 임베드 79개에서 View 이름과 환경·프로젝트 소유 또는 본사 지원 필터를 정적으로 대조했다. 기존 Base 정의는 보존했다.
- 실제 엔진 자동 검사 59개 View에서 운영 54개 모두 0건, test 프로젝트 대장 2건, test 전체 업무·지식 27건, test 프로젝트 소유 20건, test 본사 지원 1건, 기존 Task 대장 9건을 확인했다. 프로젝트·기한·Reference 세부 View 8개는 별도로 행 경로를 조회했다.
- Obsidian unresolved verbose의 기존 대상·출발 파일·횟수 34개 행은 Phase C 기준과 동일하다. 신규 미해결 Wikilink 0건이다. 보호된 예전 문서의 링크는 WARNING으로 유지했다. 분석은 파일 대상과 Base View 수준이며 모든 Markdown 제목·블록 앵커의 화면 검수까지 포함하지 않는다.
- 격리된 사본에서 잘못된 ID·속성 타입·미정의 상태·필수 누락·프로젝트 참조·경로·첨부·중복 ID를 거부했다. 완료 원본과 발급 영수증을 포함한 격리 백업 사본의 SHA-256이 복원 사본과 일치했다.

## 7. 프로젝트별 지침 적용 검증

| 시작 방식 | 실제 결과 |
|---|---|
| Vault 루트, 도구 사용 금지 | Global Revision 2.1·테스트 Vault 목적·금지 Vault 확인. 프로젝트 고유 규칙은 UNKNOWN |
| PRJ-0001, 도구 사용 금지 | Global 2.1과 시운전 합격·인수 판정 보류 및 형제 프로젝트 수정 제한 확인. Vault 루트의 목적·금지 경로는 UNKNOWN |
| PRJ-0001에서 명시적 상대 경로 읽기 | 하위 지침이 가리킨 ../../AGENTS.md 읽기를 시도했으나 하위 세션 기본 PowerShell이 액세스 거부 오류 5로 실패 |
| 승인된 PowerShell이 루트 지침을 표준입력으로 공급한 별도 프로젝트 세션 | Vault 목적·금지 경로, 프로젝트 시운전 기준, 타 프로젝트 변경 제한을 함께 확인 |

Codex CLI 0.174.0을 --ephemeral, --sandbox read-only로 실행했다. 모델이 지침을 인식한 것과 OS 접근 통제는 별개다. 실제 타 프로젝트 쓰기는 시도하지 않았다. 발급기의 --project 범위 밖 쓰기 거부는 격리 입력으로 시험했고 실제 PRJ-0002의 모든 기존 파일은 해시가 같았다. 세션 재현 명령은 [[AGENTS 변경 비교 및 교체 계획]]에 있다.

## 8. 운영 AGENTS.md 최종 개정본

[[Codex-Lab 운영 AGENTS 최종 개정본]]은 검토용 후보로 저장했다. 공통 원칙은 루트에, 상세 스키마·발급·프로젝트 생애주기·승인은 System 문서에 두었다. PRJ-0001의 test 시운전 수락 판단만 하위 지침으로 적용했다. Personal·Corporate·Projects 공통·PRJ-0002에는 추가 지침을 만들지 않았다.

## 9. 기존 지침 대비 변경

현행 루트의 시험 Vault 경계·기존 자료 보호·승인 원칙을 유지하면서 운영 후보에 소유권, 공식 원본 참조, 회의 원천화, 등록·복구 책임과 반출 승인을 명시했다. 현행·Phase B 초안·최종 후보 비교표는 [[AGENTS 변경 비교 및 교체 계획]]에 있다. 별도 Codex 프로젝트 세션의 루트 지침 인식 한계를 후보 교체 검증에 반영했다.

## 10. 백업 및 교체 계획

루트 지침을 작업 초기에 원본 바이트로 배타 복사했다. 백업과 현행 루트의 SHA-256은 `E46743514DEC5C5945C0E7047659152FB11457ADA6791A6680D53CCEFB992B7B`이다. 후보 해시와 현재 루트·백업 해시를 교체 시점에 다시 비교한다. 교체에는 별도 승인이 필요하며, 복구는 검증된 백업 바이트와 새 세션의 지침 재인식으로 확인한다. 프로젝트 백업·부분 실패 절차는 [[Backup and Recovery Guide]]에 있다.

## 11. Core Templates 설정 검토

Core Templates는 활성이고 템플릿 폴더 설정 파일은 없다. Phase C에서 실제 삽입 경로가 미설정임을 확인했다. 23개 업무 서식에는 Core 제목·날짜 토큰을 쓰고 Project 및 Project Dashboard에는 생성기 전용 코드 블록, Project Workspace Template에는 설명이 있다. Knap은 독립 입력·서식으로 검증했다. 전체 혼합 폴더를 Core 메뉴에 연결하지 않았다. 필요 시 선별된 Core 전용 폴더 지정, 설정 백업, 원래 미설정 값으로 복구하는 절차는 [[Codex-Lab User Guide]]에 있다. 메뉴 삽입은 이번 단계에서 미검증이다.

## 12. 통합 업무 시나리오

| 시나리오 | 입력과 실제 결과 |
|---|---|
| A. Meeting → Action | 가상 회의 보충 안건으로 증빙 색인과 장비 목록의 식별자 대조를 합의한 상황을 구성했다. 기존 Action은 시험계획 검토로 산출물이 달랐다. 신규 PRJ-0001-ACN-0002를 회의와 연결했다. 담당·기한·추가 Decision은 입력하지 않았다. |
| B. Shared Knowledge | RFC 3339의 기존 출처를 검색했다. RFC Editor HTML은 Defuddle에서 빈 결과였고 IETF Datatracker의 동일 공개 원문에서 §5.6 날짜 문법을 추출했다. SHR-REF-0002에 제목·발행처·수집일·원문과 적용 메모를 기록하고 기존 SHR-KNW-0001 및 Tools & Platforms MOC의 test 영역에 연결했다. |
| C. Batch | 격리한 CSV·Knap 서식의 validate → dry-run → batch → 발급 → JSON 재실행을 확인했다. 실제 Vault에 일괄 시험용 Task를 추가하지 않았다. |
| D. Portfolio | CLI 소유 집합 12건과 8건은 통합 20건과 일치했다. 동일 COR-ACN-0001이 양쪽 지원 표에 나오며 본사 지원 통합은 1건이다. 실제 앱 DOM 4개 Dashboard의 관련 표 10개에서 프로젝트 Actions 2·1, 지원 각 1, Portfolio 시범 Action 3, 최근 20, 전체 미결 13, 기한 초과 1, 시범 본사 지원 1, 운영 Portfolio Action 0건을 확인했다. |
| E. Integrity & Recovery | 임시 루트에서 잘못된 입력과 부분 실패를 만들고 복구했다. 사용자 본문과 충돌 파일을 보존했고 미완료 예약 이후 같은 제목의 신규 발급도 거부했다. |

공개 원문의 날짜 구성과 Vault 기준일의 업무상 해석을 별도로 기록했다. [RFC 3339 §5.6](https://datatracker.ietf.org/doc/html/rfc3339#section-5.6)

## 13. 사용자 매뉴얼

| 문서 | 사용 시점 |
|---|---|
| [[Codex-Lab User Guide]] | 구조·영역별 업무·Templates/Bases·보안·인계 등 20개 사용 항목 |
| [[Codex Command Reference]] | 업무별 자연어 요청과 승인 범위 선택 |
| [[Daily Workflow]] | 하루 시작·회의·기록·종료, 주간 및 월간 보고 |
| [[Backup and Recovery Guide]] | 해시 기준선·잠금·예약·충돌·격리 복원 |
| [[Production Activation Checklist]] | 운영 승인 및 전환 누락 확인 |

## 14. 자연어 명령 카탈로그

[[Codex Command Reference]]에 Personal, Corporate, Project Management, Project Controls, Meeting, Action, Issue, Risk, Decision, Knowledge, Technical Reference, Inbox Processing, Portfolio Reporting, Batch Generation, Data Integrity, Project Lifecycle, Backup & Recovery의 **17개 영역**을 수록했다. 각 행은 입력·프롬프트·참조 절차·예상 결과·승인 조건을 포함한다. 외부 전송이나 실행 승인을 대신하는 예약 자동화는 구성하지 않았다.

## 15. 최종 생성·변경 파일

신규 19개에는 스크립트·매뉴얼 외에 실제 발급 원천 2개, 키별 영수증 2개, 잠금 파일 1개, 루트 바이트 백업이 포함된다.

- `30 - Projects/PRJ-0001/AGENTS.md`
- `30 - Projects/PRJ-0001/Records/PRJ-0001-ACN-0002 - 증빙 색인과 장비 목록 대조.md`
- `50 - Resources/SHR-REF-0002 - RFC 3339 날짜와 타임스탬프.md`
- `80 - System/Guidelines/AGENTS 변경 비교 및 교체 계획.md`
- `80 - System/Guidelines/Backup and Recovery Guide.md`
- `80 - System/Guidelines/Codex Command Reference.md`
- `80 - System/Guidelines/Codex-Lab Root AGENTS.pre-Phase-D.bak`
- `80 - System/Guidelines/Codex-Lab User Guide.md`
- `80 - System/Guidelines/Codex-Lab 운영 AGENTS 최종 개정본.md`
- `80 - System/Guidelines/Daily Workflow.md`
- `80 - System/Guidelines/Production Activation Checklist.md`
- `80 - System/Guidelines/STEP 11 Phase D 검증 보고서.md`
- `80 - System/Issuance/0145912b4ee782e08dd43d3e6adb9364af09817a4e53a3427758385bd613b21e.json`
- `80 - System/Issuance/13c5010635dd14e3f1335b3f5e579e91a05fd0de02e1f81a860558bb9beddf02.json`
- `80 - System/Issuance/records.lock`
- `80 - System/Scripts/verify_work_records.py`
- `80 - System/Scripts/work_records.py`
- `80 - System/Workflows/Examples/phase-d-requests.json`
- `80 - System/Workflows/Operations Workflow.md`

| 기존 파일 | 변경 근거 |
|---|---|
| `.obsidian/workspace.json` | CLI open에 따른 앱 상태 자동 갱신 |
| `00 - Home/Global Home.md` | 운영 가이드·명령 카탈로그 진입점 |
| `40 - Knowledge/SHR-KNW-0001 - 기준일 구분 학습 기록.md` | 공개 기술 원천 및 적용 메모 연결 |
| `60 - MOC/Tools & Platforms MOC.md` | 명시적으로 표시한 test 지식·Reference 연결 |
| `80 - System/Schemas/ID and Naming Convention.md` | 기존 원천·보관 ID와 단일 예약 경로의 관계 명시 |
| `80 - System/Scripts/Create-Project.mjs` | production 실제 쓰기 가드 1개 추가 |
| `80 - System/Workflows/Project Creation Workflow.md` | 조회·변경·선택 모듈·논리적 종료·인계 |
| `80 - System/Workflows/Record Authoring Guide.md` | 업무 발급기·재시도·수정 절차 |
| `30 - Projects/PRJ-0001/Records/PRJ-0001-MTG-0001 - 모의 데이터센터 공정회의.md` | 모의 보충 안건과 새 Action 원천 연결 |

## 16. 기존 파일 무결성

기준선 116개 중 107개의 SHA-256이 같았다. 의도한 변경 8개와 Obsidian의 workspace.json 자동 갱신 1개를 15절에 기재했다. 기존 파일 삭제 0개, 최종 파일 135개다. 루트 AGENTS와 백업 해시가 동일하며 Global AGENTS와 기존 Reference 9개가 각각 변경 전 해시와 일치했다. Integration-Test·Knap-Test 18개 파일, 기존 발급 manifest·마커, Templates·Bases와 PRJ-0002의 기존 파일도 보존됐다. 공식 업무자료·기밀 자료를 반입하지 않았다. Sync·Publish·설정 수정은 수행하지 않았다.

## 17. 판정

| 판정 | 범위 |
|---|---|
| PASS | 44개 격리 회귀, 신규 2건·동일 입력 재실행, 원천 ID 29개, 실제 Base 집계·환경 분리 및 변경 영향 표의 앱 행 수, 지침 후보·매뉴얼·백업 바이트 |
| WARNING | 전체 엔진 검사는 기존 미해결 링크 34개 행 때문에 WARNING이다. 엔진 데이터 대조 자체는 PASS다. 앱 상태 파일이 자동 변경됐다. 하위 시작에서 루트 지침 자동 로딩을 확인하지 못했다. |
| FAIL | 하위 비대화형 세션의 기본 PowerShell 루트 파일 읽기, 첫 RFC Editor HTML의 Defuddle 추출은 실패했다. 명시적 지침 전달 및 동일 문서의 공개 대체 HTML은 성공했다. 최종 발급·데이터 검사 오류 0건 |
| UNVERIFIED | 실운영 양성 데이터, 실제 운영 백업 저장소·복원 및 권한 경계, Core 메뉴 삽입, 모든 화면의 픽셀 검수. production 활성화와 루트 교체는 승인 대기 |

## 18. 남은 기술적 문제

기본 PowerShell 프로세스 시작 오류는 자식 세션에서도 재현됐다. 승인된 Windows PowerShell 5.1 절차와 명시적 루트 지침 전달 방법을 검증했다. Daemon 업데이트·보안 정책·프로필은 변경하지 않았다. Defuddle 결과는 URL의 HTML 구조에 따라 달라져 내용 검증이 필요하다. 단일 발급기는 현재 Windows의 파일 잠금과 같은 볼륨의 배타적 게시 기능을 사용한다. 다른 파일시스템·공유 저장소에서의 동시 발급은 별도 검증 대상이다.

## 19. 실제 운영 전 필요한 승인

1. 운영 책임자·보안 등급·허용 자료·저장 위치·타 프로젝트 열람 및 공통 반출 기준.
2. 실제 백업 위치·보존 기간·복구 책임자와 운영 복원 시험 범위.
3. 최종 운영 루트 AGENTS.md 교체 승인. 후보와 바이트 백업을 함께 검토한다.
4. production 쓰기 활성화의 대상·시점과 최초 실프로젝트 등록·실자료 반입 범위. 기존 가드를 변경하기 전 해당 승인과 회귀 검증이 필요하다.

## 20. 최종 운영 전환 체크리스트

- [x] 기존 프로젝트·ID·시범 데이터 보존과 운영 View 배제 확인
- [x] 업무 발급·경로 보호·복구, CLI 및 앱 표시 검증
- [x] 운영 후보·변경 비교·루트 백업·프로젝트 지침 및 사용자 가이드 준비
- [ ] 운영 권한·자료 반입·실제 백업 정책 승인 및 복원 시험
- [ ] 필요 시 Core 메뉴 전용 폴더 승인 및 삽입 검증
- [ ] 루트 교체와 production 활성화를 각각 승인하고 실제 운영 양성 샘플 검증

운영 개시 결정은 [[Production Activation Checklist]]에 승인자·범위·시각과 함께 기록한다.
