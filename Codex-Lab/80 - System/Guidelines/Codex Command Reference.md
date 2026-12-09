# Codex 자연어 명령 카탈로그

요청 첫 줄에 Vault·환경·허용 범위와 조회/초안/쓰기를 지정한다. 아래 예시는 Codex에 전달하는 자연어 요청이다. 예약 실행이나 자동 승인 기능은 구성하지 않았다.

| 영역 | 필요한 입력 | 프롬프트 예시 | 참조 절차 | 예상 결과 | 승인 조건 |
|---|---|---|---|---|---|
| Personal | 개인 학습 Task | test 개인 학습 미완료 Task를 조회하고 원천과 기한을 보여 줘. | [[Record Authoring Guide\|기록]] | 개인 행과 기한 | 조회만 |
| Corporate | 관련 프로젝트 ID | 본사 소유 복수 프로젝트 지원 Action을 한 번씩 모아 줘. | [[Operations Workflow#Portfolio 보고\|보고]] | 고유 Action 및 관련 ID | 조회만 |
| Project Management | PRJ-0001, 기준일 | 이 프로젝트의 이정표·미결 Task와 본사 지원을 별도로 정리해 줘. | [[Project Creation Workflow\|프로젝트]] | 소유 현황과 지원 목록 | 다른 프로젝트 접근 시 별도 승인 |
| Project Controls | 가상 Revision·Data Date·분석 근거 | 공식 파일은 그대로 두고 U01 Health Check 초안을 작성해 줘. | [[Operations Workflow#Project Controls\|공정]] | 기준·분모·예외·미검증 항목 | 저장 범위와 test 쓰기 확인 |
| Meeting | 원문·회의 ID | 기존 회의를 찾아 합의된 조치와 보류 사안을 원문 근거별로 정리해 줘. | [[Operations Workflow#회의 처리\|회의]] | 회의 요약 및 생성 계획 | 등록 전 대상 승인 |
| Action | 근거 회의·합의 문구 | 기존 Action과 대조하고 합의된 항목의 Dry Run을 보여 줘. | [[Record Authoring Guide\|기록]] | 예정 ID·경로 | --apply 전 쓰기 승인 |
| Issue | 발생 사실·근거 | 이미 발생한 증빙 누락의 기존 Issue와 해소 Action을 찾아 줘. | [[Operations Workflow#회의 처리\|회의]] | Issue 후보와 링크 | 새 기록 생성 시 승인 |
| Risk | 불확실한 사건·영향 | 미래 인수 지연 가능성을 Risk로 정리하고 완화 Action 후보를 제시해 줘. | [[Operations Workflow#회의 처리\|회의]] | 위험·발동 조건·대응 | 미확정 담당·기한 생략, 쓰기 승인 |
| Decision | 선택지·결정 근거 | 회의 근거에 비춰 제안과 확정 결정을 구분하고 Evidence 링크를 제시해 줘. | [[Operations Workflow#회의 처리\|회의]] | Decision 초안 | 승인 상태 변경 시 실제 근거 확인 |
| Knowledge | 학습 메모·소유 영역 | 기존 지식을 검색하고 재적용 조건을 정리해 주제 MOC를 추천해 줘. | [[Operations Workflow#지식 및 Inbox\|지식]] | 중복 후보와 분류 | 공통 반출 시 소유자 승인 |
| Technical Reference | 공개 URL | 접근 가능한 원문의 제목·발행처·수집일을 확인하고 기존 출처와 대조해 줘. | [[Operations Workflow#외부 기술자료 수집\|수집]] | Reference 후보와 추출 근거 | 접근 허용·저장 범위 확인 |
| Inbox Processing | 선택한 Inbox 항목 | 선택한 항목만 개인·본사·프로젝트·공통 후보로 분류하고 원본 위치를 보존해 줘. | [[Operations Workflow#지식 및 Inbox\|지식]] | 분류안·중복 후보 | 이동 및 반출 별도 승인 |
| Portfolio Reporting | 환경·주간/월간 기준일 | test Portfolio의 미결·초과·최근 변경을 소유 ID 기준으로 주간 보고 초안에 정리해 줘. | [[Operations Workflow#Portfolio 보고\|보고]] | 시점·View·원천 링크 | 외부 발송 별도 승인 |
| Batch Generation | 입력 JSON/CSV·서식·허용 범위 | 격리 스테이징에 Knap Dry Run 후 원천 발급 계획과 충돌을 보여 줘. | [[Operations Workflow#일괄 생성\|일괄]] | 예정 경로·입력 키·충돌 | 실제 배치 생성 전 승인 |
| Data Integrity | Vault·검사 범위 | 읽기 전용 audit와 실제 Base 조회로 ID·타입·소유 경로·환경을 대조해 줘. | [[Record Authoring Guide\|검사]] | 판정·오류 파일·조회 수 | 읽기 전용, 수정 별도 승인 |
| Project Lifecycle | ID·사유·인계 대상 | PRJ-0001 종료를 가정해 미결 업무·교훈 후보와 인계 목록만 작성해 줘. | [[Project Creation Workflow\|프로젝트]] | 종료 계획·조회 결과 | 실제 종료·이동 별도 승인 |
| Backup & Recovery | 범위·복구 시점·백업 위치 | 선택한 프로젝트의 원천·발급 이력 해시 목록과 격리 복원 계획을 만들어 줘. | [[Backup and Recovery Guide\|백업]] | 복원 범위·검증 기준 | 외부 복사·실제 복원 별도 승인 |
