# Project Creation Workflow

1. 요청 목적, 표시명, 담당자, 환경을 확인한다.
2. 정보보안과 저장 범위를 확인한다. Phase B는 가상 데이터만 사용한다.
3. 기존 프로젝트와 보관 이력을 조회하여 미발급 ID를 선택한다.
4. [[Project Workspace Template]]에서 유형을 고른다.
5. 필수 구조와 필요한 선택 모듈을 결정한다.
6. 30 - Projects/PRJ-NNNN 아래 예정 경로와 충돌 여부를 확인한다.
7. 아래 명령으로 Dry Run을 실행한다.
8. 검토된 범위에서 --dry-run을 제거하고 실행한다.
9. [[70 - Databases/Project Register.base]]의 해당 환경에서 조회한다.
10. 프로젝트 노트, 대시보드 링크 및 소유 범위 필터를 확인한다.
11. 완료·미완료 경로와 검증 결과를 보고한다.

```powershell
node '80 - System/Scripts/Create-Project.mjs' PRJ-0001 'Sample Data Center Project' 'Data Center' test 'Project Controls' Engineering Construction Commissioning --dry-run
```

Node.js 기본 파일 API를 사용한다. 배타적 생성과 잠금에 추가 패키지가 필요 없다. 생성 경로는 스크립트 위치를 기준으로 결정한다. Dry Run은 existing과 pending을 출력한다. 파일 생성이 중간에 실패하면 완료·미완료 경로를 점검하고 동일 입력으로 재실행한다. 강제 종료로 잠금이 남거나 발급 정보 작성 전에 중단되면 프로세스 종료 여부와 해당 경로를 확인하고 승인된 범위에서 복구한다.

종료 상태와 종료 사유를 프로젝트 노트에 기록한다. 발급 기록과 ID를 보존하고, 보관 영역으로 이전할 경우 링크와 대장을 검증한다.

## Phase D · 생성 이후의 생애주기

| 단계 | 입력 및 작업 | 완료 증거 |
|---|---|---|
| 식별·등록 | 프로젝트 등록 권한과 저장 범위를 확인하고 Project Register, 보관 대표 노트와 기존 발급 폴더를 검색한다. 전 환경의 최대 발급 번호·결번을 확인하고 미발급 후보를 고른다. 생성기의 배타 생성·잠금이 최종 예약한다. | Dry Run 목록과 승인된 입력, manifest·완료 마커 |
| 조회 | 프로젝트 ID 및 environment로 대표 노트를 조회한다. 같은 프로젝트 Dashboard에서 소유 업무와 본사 지원을 각각 연다. | 원천 ID·소유 영역·기준일 |
| 정보 갱신 | 변경 근거와 기존 해시를 확인해 대표 노트의 표시명·설명·updated 등 승인 필드만 갱신한다. 표시명이 바뀌면 Dashboard 표제도 확인한다. | ID·경로·링크 동일, 변경 이력 |
| 모듈 추가 | Workspace Rules의 모듈명과 필요성을 확인한다. 승인 후 해당 프로젝트 아래 충돌 없는 폴더만 추가하고 대표 노트의 modules를 갱신한다. | 대상 폴더 및 대표 노트 일치 |
| 종료·논리적 보관 | 미결 Task·Action, Issue·Risk, 미승인 Decision과 교훈 후보를 검토한다. 인계받을 사람·시점이 합의된 항목만 인계한다. 종료 승인 후 대표 노트에 closed/cancelled와 근거·updated를 기록한다. | Active 제외, Closed 포함, 원천 ID·경로와 미결 기록 보존 |
| 교훈 인계 | 프로젝트 경험의 근거·재적용 조건을 정리한다. 공통화는 소유자의 반출 승인 및 비식별 검토 후 별도 shared 기록으로 연결한다. | 원본·공통본의 출처와 승인 범위 |

생성 manifest는 최초 입력의 발급 증거다. 후속 정보나 모듈 편집으로 manifest를 바꾸지 않는다. 기존 프로젝트의 복구 Dry Run에는 최초 생성 입력을 사용한다. 실제 운영 활성화 전 생성기의 production 쓰기는 차단된다. 현재 PRJ-0001·0002의 ID와 환경을 유지한다.
