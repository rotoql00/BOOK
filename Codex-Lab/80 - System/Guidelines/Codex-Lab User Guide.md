# Codex-Lab User Guide

**시작 화면**은 [[00 - Home/Global Home]], **시범 업무**는 [[00 - Home/Test Dashboard]]다. 처음 사용할 때는 조회 → 대상 확인 → Dry Run → 승인된 범위의 생성 → 조회 검증 순서로 진행한다.

| 업무 | 사용하는 방법 |
|---|---|
| 1. 전체 구조 | Personal·Corporate·Projects는 업무 소유 영역이다. Knowledge는 공통 지식, Resources는 참고자료, MOC는 주제 입구다. Databases의 Base가 원천 노트를 조회하고 System은 규칙·서식·도구를 보관한다. |
| 2. 개인 | [[10 - Personal/Personal Dashboard]]에서 개인 Tasks·학습·기술 프로젝트·최근 기록을 조회한다. personal 소유의 업무 요청을 만든다. |
| 3. 본사 | [[20 - Corporate/Corporate Dashboard]]에서 회의·Action·Issue·Risk·Decision을 관리한다. 복수 프로젝트 지원은 corporate 소유 한 건에 related_project_ids 목록을 사용한다. |
| 4. 신규 프로젝트 | [[Project Creation Workflow]]에서 미발급 ID·이름·유형·선택 모듈·환경을 확인한다. 승인된 등록 입력으로 생성기 Dry Run을 확인한다. 현재는 test 쓰기만 허용한다. |
| 5. 프로젝트별 업무 | 해당 대표 노트에서 Dashboard에 들어간다. 입력에 project_id를 명시하고 발급 명령에 --project를 사용하면 다른 프로젝트 입력을 거부한다. |
| 6. 회의와 Action | [[Operations Workflow]]의 회의 절차로 기존 ID를 검색한다. 하나의 실제 조치를 하나의 Action으로 만들고 회의록에는 해당 노트를 연결한다. |
| 7. Issue·Risk·Decision | 발생한 문제, 불확실한 미래 사건, 근거가 있는 결정·제안을 각각 구분한다. 조치는 Action으로 연결한다. 승인 근거 없는 Decision은 proposed로 둔다. |
| 8. 공정 및 분석 | 원본 참조·버전·Data Date·Calendar·계산 조건을 확인한다. Update, Health Check, Delay, Recovery, Commissioning 서식에 분석과 미확인 범위를 기록한다. |
| 9. 공통 지식 | 출처와 재사용 조건을 기록하고 실제 Knowledge·Reference와 주제 MOC에 연결한다. 프로젝트 내부 자료의 공통 반출은 승인을 확인한다. |
| 10. 외부 자료 | 공개 접근 가능한 원문을 확인하고 Defuddle로 본문 추출을 검증한다. 제목·발행처·URL·수집일을 남기며 원문과 사용자 해석을 분리한다. |
| 11. Portfolio | [[00 - Home/Portfolio Dashboard]]에서 프로젝트 소유 기준으로 집계한다. 본사 지원은 각 관련 프로젝트에서 보여도 통합 소유 건수에는 더하지 않는다. |
| 12. Templates·Bases | [[Record Authoring Guide]]에서 23종 중 서식을 고른다. 업무 생성기는 제목·날짜·Properties를 채운다. 등록 후 유형명과 환경이 맞는 Base View를 연다. |
| 13. 자연어 요청 | 예를 들어 “PRJ-0001 test의 기존 미결 Action을 조회하고 오늘 회의의 신규 후보만 보여 줘”라고 요청한다. [[Codex Command Reference]]에서 입력과 승인 조건을 확인한다. |
| 14. 읽기·쓰기 | audit, Base 조회와 create 기본값은 읽기 전용이다. 기존 기록 수정 및 --apply는 승인 범위와 변경 전 해시를 확인한다. |
| 15. 작업 범위 | 루트/프로젝트에서 받은 지침을 각각 확인한다. 프로젝트 바로 시작 시 상위 지침을 명시적으로 공급할 수 있다. 관련 링크는 열람·변경 권한을 부여하지 않는다. |
| 16. 시범 데이터 | test 프로젝트 2개와 원천 기록을 유지한다. 시범 기능 검증은 별도 Test Dashboard를 사용한다. |
| 17. 오류와 충돌 | 미정의 상태·ID·링크 오류는 자동 수정하지 않는다. 충돌 시 기존 노트·입력 키·영수증을 대조한다. 부분 실패는 같은 요청으로 복구한다. |
| 18. 백업과 복구 | [[Backup and Recovery Guide]]에서 프로젝트·공통 시스템·발급 이력을 일관된 시점에 보존하고 격리 복원을 검증한다. |
| 19. 종료·인계 | 종료 근거, 미결 업무, 미확정 결정 및 교훈의 인계를 검토한다. 승인 후 closed/cancelled로 논리적 보관하고 ID·경로를 유지한다. |
| 20. 보안·자료 반입 | [[Production Activation Checklist]]에서 보안 등급, 승인 원본, 저장 범위, 공유 대상 및 운영 활성화를 확인한다. 현재는 가상 자료와 승인된 공개 참고자료만 사용한다. |

## Core Templates와 자동화 서식

Core Templates 플러그인은 켜져 있으며 전용 폴더 설정은 없다. 기존 Templates에는 Core 토큰을 쓰는 23개 업무 서식, 생성기 전용 Project와 Project Dashboard, 설명용 Project Workspace Template이 함께 있다. 현재는 복사·치환 또는 발급기를 사용한다. Knap은 별도의 서식과 명시적 입력 JSON/CSV로 실행한다.

메뉴 사용을 승인할 경우 Core 전용 폴더에 필요한 업무 서식만 선별 배치하고 원본과 버전을 추적한다. 기존 생성기가 직접 읽는 파일은 현 경로를 유지한다. 설정 변경 대상은 Core Templates의 Template folder location이다. 변경 전 설정 파일의 존재 여부·값·해시를 저장하고 복구 시 이전 값(현재 미설정)을 복원한다. 메뉴 삽입 및 서식 동기화는 승인 후 검증할 항목이다.

[[Daily Workflow]]에서 매일 확인할 화면을, [[STEP 11 Phase D 검증 보고서]]에서 실행 증거와 미검증 항목을 확인할 수 있다.
