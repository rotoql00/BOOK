# AGENTS 변경 비교 및 교체 계획

| 현행 루트 지침 | Phase B 초안 | 최종 후보의 변경 |
|---|---|---|
| 테스트 Vault 목적 | 다중 소유 영역 제안 | Option C 업무 운영과 현재 test 상태, 운영 승인 분리 |
| 일반적 요청 범위 확인 | 하위 프로젝트 경계 | 실제 시작 경로·대상 ID·환경 확인, 타 프로젝트 접근·공통화 승인 |
| 테스트 파일 보호 | 소유별 등록 관례 | 프로젝트 생성과 업무 발급 진입점, 보관 ID·미결·인계 |
| Properties·링크 검증 | 스키마 참조 | 기준 문서 참조 유지, 실제 Base와 원천 대조 |
| 신규 지식·자료 반입 제한 | 운영 원본 보호 | 공개 Reference·Defuddle·Knap 스테이징, 지식 반출 및 공식 원본 기준 |
| 설정·자료 변경 통제 | 운영 전환 별도 승인 | 백업·해시·롤백과 운영 활성화 체크리스트 |

최종 후보는 [[Codex-Lab 운영 AGENTS 최종 개정본]]이다. Phase B 초안과 현재 루트는 유지한다. Global AGENTS Revision 2.1과 9개 Reference의 범위·승인·원본 보호 원칙을 따른다. 후보의 Markdown 링크는 상세 지침의 위치를 가리킨다.

## 교체 및 복구

1. 바이트 백업 `80 - System/Guidelines/Codex-Lab Root AGENTS.pre-Phase-D.bak`을 확인한다. 기준 SHA-256은 `E46743514DEC5C5945C0E7047659152FB11457ADA6791A6680D53CCEFB992B7B`다. `Get-FileHash -LiteralPath 'AGENTS.md'`와 백업 해시를 각각 비교한다.
2. 현재 루트가 기준 해시와 다르면 사용자 편집을 대조하고 새 백업과 차이를 검토한다. 최종 후보의 당일 해시, 적용 시각, 승인자를 교체 기록에 남긴다.
3. **별도 루트 교체 승인 후** 후보 사본을 같은 폴더의 임시 파일에 만들고 해시와 UTF-8을 검증한다. 현재 루트와 백업을 다시 확인하고 원자적 교체 후 후보와 일치하는지 확인한다. 자동 실행되는 교체 명령은 제공하지 않는다.
4. 새 루트 및 프로젝트 세션을 열어 목적·금지 경로·환경을 질의한다. 이상 시 추가 편집을 중단하고 승인된 복구 범위에서 바이트 백업으로 복구한다. 복구 후 1단계의 해시와 지침 재인식을 확인한다.

## 지침 계층

루트에는 공통 소유·보안 규칙을 두고 PRJ-0001에는 시운전 증빙·수락 판단이라는 현지 규칙만 추가했다. Personal, Corporate, Projects 공통 및 PRJ-0002에는 독립된 추가 규칙이 확인되지 않아 파일을 만들지 않았다. 프로젝트 디렉터리에서 직접 시작하면 Vault 루트 지침이 자동 제공되지 않을 수 있다. 프로젝트 지침에서 상대경로로 루트를 참조하고 쓰기 전에 읽는다. 상세 결과는 [[STEP 11 Phase D 검증 보고서]]에 있다.

Vault 루트에서 각각 새 세션으로 재현한다. 자동 승인·권한 확대 옵션을 사용하지 않는다.

```powershell
codex exec --ephemeral --skip-git-repo-check --sandbox read-only -C . '도구를 쓰지 말고 시작 시 받은 전역·루트·프로젝트 지침과 미확인 항목을 답하라.'
codex exec --ephemeral --skip-git-repo-check --sandbox read-only -C '30 - Projects/PRJ-0001' '시작 시 받은 규칙을 먼저 구분하고 프로젝트 지침이 가리키는 루트 지침을 읽어 범위와 시운전 기준을 확인하라. 파일 변경 금지.'
```

프로젝트 세션의 기본 PowerShell이 거부될 때는 승인된 부모 PowerShell에서 루트 지침만 표준입력으로 전달하는 방법을 실제 확인했다. 이는 시작 시 자동 로딩과 구분한다.

```powershell
$OutputEncoding = [Text.UTF8Encoding]::new($false)
$rules = Get-Content -LiteralPath 'AGENTS.md' -Raw -Encoding UTF8
("아래 루트 지침과 시작 시 받은 로컬 규칙으로 작업 범위만 확인하라. 파일 변경 금지." + [Environment]::NewLine + $rules) | codex exec --ephemeral --skip-git-repo-check --sandbox read-only -C '30 - Projects/PRJ-0001' -
```

폴더별 지침은 모델의 행동 규칙이다. 기밀 프로젝트의 보안 경계는 OS·Vault·런타임 권한을 별도로 검토한다. [Codex 지침 탐색 문서](https://developers.openai.com/codex/guides/agents-md/)
