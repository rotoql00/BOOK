# Properties Dictionary

관리 레코드 공통 필수는 `id`, `type`, `scope`, `environment`, `created`이다. 일반 지식 노트와 탐색용 페이지는 자유 형식으로 유지한다. 등록 대상으로 편입하는 지식 노트에만 공통 필수를 적용한다. 프로젝트 대시보드의 scope, project_id, environment는 조회 컨텍스트다.

| 키 | Obsidian 타입 | 기준 |
|---|---|---|
| id, project_id | 텍스트 | 발급 ID. project_id는 project 소유에서 필수이며 Project 노트는 id와 동일 |
| type, scope, environment | 텍스트 | 소문자 값. scope는 소유 영역 personal, corporate, project, shared |
| related_project_ids | 목록 | 지원 대상 ID 목록. 본사 및 복수 프로젝트 연결에 사용 |
| project_name, project_type | 텍스트 | Project 필수. 표시명과 유형 |
| modules | 목록 | Project 선택 모듈 |
| status | 텍스트 | 상태형 문서에 필수. [[Status Dictionary]] 참조 |
| priority | 숫자 | 선택. 정수 1~5, 1이 최우선 |
| owner | 텍스트 | 선택. 담당자 표시명 또는 팀 |
| created, updated, due | 날짜 | YYYY-MM-DD. 로컬 날짜. updated는 변경 시, due는 기한이 있을 때 기록 |
| related | 목록 | 따옴표로 감싼 Wikilink 문자열 |
| source | 텍스트 | 출처 URL 또는 Vault 밖 식별 가능한 근거 |
| source_activity_id, source_wbs_id, source_document_no | 텍스트 | 선택. 공식 시스템의 식별자 원문 |
| tags | 태그 목록 | [[Tags Convention]] 참조 |

날짜는 실제 달력 날짜로 기록한다. ID와 텍스트는 따옴표로 감싸며 목록 항목은 문자열이다. 선택 단일값이 비면 키를 생략하고 선택 목록은 생략하거나 []를 사용한다. 숫자 0과 빈 값의 의미는 구분한다. Vault 전체에서 동일 키에 같은 타입을 사용한다. 기존 테스트 status도 텍스트이며 기존 어휘는 해당 시험에만 적용한다.

테스트는 environment: test다. 운영 후보 경로는 10 - Personal/Records, 20 - Corporate/Records, 30 - Projects의 ID별 프로젝트 루트 및 Records이다. 이 경로와 맞는 소유 영역, 유효한 ID, environment: production을 모두 충족해야 한다. 실제 자료 반입은 별도 승인 대상이다. Knap-Test, Integration-Test 및 Archive는 이 대장 범위 밖이다.

## Phase C 대장 확장

| 키 | 타입 | 적용 범위 |
|---|---|---|
| record_kind | 텍스트 | 기존 유형의 특화 서식 구분. 작성 가이드의 type 조합만 사용 |
| data_date | 날짜 | 공정표의 데이터 기준일 |
| report_date | 날짜 | 보고에 반영한 정보의 기준일 |

shared 등록 기록은 40 - Knowledge, 외부 참고자료(reference)는 50 - Resources에 보관한다. 프로젝트 소유 등록 기록은 해당 Records에 둔다. 일반 지식 문서는 자유 형식으로 작성할 수 있다. 개인 Records에서 학습은 learning 하위 주제 태그, 개인 기술 프로젝트는 personal-development 태그로 조회한다.
