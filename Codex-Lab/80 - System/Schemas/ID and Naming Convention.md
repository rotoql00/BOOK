# ID and Naming Convention

프로젝트 ID는 PRJ-0001~PRJ-9999의 텍스트이며 프로젝트명 변경과 종료 후에도 유지한다. 프로젝트 폴더는 PRJ-NNNN, 대표 노트와 대시보드는 각각 PRJ-NNNN - Project.md와 PRJ-NNNN - Dashboard.md다.

업무 노트 ID는 소유 영역 + 유형 Prefix + 4자리 일련번호다. 예시는 PRJ-0001-TSK-0001, PER-TSK-0001, COR-ACN-0001이다. 공유 등록 기록에 SHR을 사용한다. 파일명은 <ID> - <제목>.md 형식이다. 금지 문자, 제어 문자, 끝 공백과 점 및 Windows 예약 장치명을 검사한다. 공식 Activity ID, WBS ID, 문서번호는 별도 텍스트 키에 기록한다.

발급 전에 운영·시험·보관 이력에서 해당 ID를 조회한다. 프로젝트 생성기는 배타적 폴더 생성과 잠금으로 같은 ID의 동시 발급을 막는다. 프로젝트 종료 시 대표 노트와 발급 기록을 보존한다. 업무 문서 ID는 발생 영역과 유형별 발급 담당자가 한 번에 한 건씩 발급하고 기존 등록 및 보관 기록을 확인한다. 발급된 번호와 결번은 재사용하지 않는다.

Workspace Rules.json은 유형, 모듈, Prefix, 상태 열거값의 기준이다. Markdown 표는 개정 시 JSON에서 재생성하거나 대조하며 Task Register 상태식을 함께 갱신하고 실제 Bases 조회를 다시 검증한다.

## Phase D 업무 발급 경로

발급 담당자는 [[Record Authoring Guide]]의 업무 발급기를 사용한다. Phase B/C의 기존 원천 및 보관 ID를 유지하며 신규 건의 예약·완료 영수증은 `80 - System/Issuance`에 보존한다. 기존 자료와 해당 영수증을 동일 잠금 안에서 조회해 다음 번호를 정한다. 원천 노트는 한 곳에서 관리하고 영수증은 발급 이력으로 백업한다. 수동 번호 선점과 Knap의 직접 업무 ID 발급은 사용하지 않는다. PRJ-NNNN 프로젝트 ID는 기존 프로젝트 생성기의 배타 생성 및 manifest가 담당한다.
