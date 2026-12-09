# Codex-Lab 운영 AGENTS 개정 초안

검토용 초안. 루트 적용은 운영 전환 승인 후 별도로 수행한다.

- 10 - Personal은 개인 기록과 학습, 20 - Corporate는 본사 기록과 지원, 30 - Projects는 프로젝트 소유 기록을 관리한다. 공용 지식은 shared 소유로 관리한다.
- [[Properties Dictionary]], [[Tags Convention]], [[ID and Naming Convention]]을 적용한다. 프로젝트 간 지원 업무는 소유 영역을 유지하고 related_project_ids로 연결한다.
- [[Project Creation Workflow]]에 따라 생성하고 종료한다. 종료 근거와 발급 이력을 보존한다.
- 변경 범위는 요청에서 승인한 프로젝트와 경로로 제한한다. 타 프로젝트 열람과 수정은 요청 범위와 소유자 권한을 확인한다. 링크 참조는 변경 권한을 부여하지 않는다.
- test와 production을 분리한다. 운영 View는 환경과 승인 경로를 함께 검증한다.
- 공식 시스템의 원본은 읽기 전용으로 다루고 공식 식별자를 별도 속성에 보존한다.
- 프로젝트에 고유한 실행 규칙이 있을 때만 하위 AGENTS.md를 둔다. 새 Codex 세션을 루트와 지정 프로젝트 작업 디렉터리에서 각각 시작하여 실제 적용 파일과 적용 범위를 확인한다. 작업 디렉터리의 실제 경로를 확인하고, 루트에서 해당 경로까지 AGENTS.md와 AGENTS.override.md를 탐색한다. 하위 규칙과 상위 제한의 우선순위를 대표 작업으로 확인한다.
