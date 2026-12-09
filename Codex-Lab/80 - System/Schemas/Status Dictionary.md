# Status Dictionary

| type | 진행 계열 | 종료 |
|---|---|---|
| project | planned, active, on_hold | closed, cancelled |
| task | open, in_progress, blocked | done, cancelled |
| action | open, in_progress, blocked | done, cancelled |
| issue | open, investigating, blocked | resolved, closed, cancelled |
| activity | planned, in_progress, blocked | done, cancelled |
| risk | identified, monitoring, mitigating | closed, accepted |
| decision | proposed | approved, rejected, superseded |
| milestone | planned | achieved, cancelled |

나머지 유형에는 상태를 부여하지 않는다. 누락 또는 미정의 상태는 미분류다. 업무 기한은 종료 → 미분류 상태 → 기한 없음 → 기한 초과 → 당일 → 예정 순으로 판정한다. 취소와 완료의 의미는 원래 status로 확인한다.
