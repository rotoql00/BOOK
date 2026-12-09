---
id:
type: "analysis"
scope: "project"
project_id:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
record_kind: "recovery-plan"
related: []
---

# {{title}}

회복 대안의 전제와 실행 가능한 조치를 검토한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 지연 근거

원인, 발생일·확인일, Delay Analysis와 Fragnet, 영향 Activity·선후행 관계를 연결한다.

## 대안 비교

Mitigation 및 Recovery Measures별 투입 조건, Critical Path·Milestone 영향, 예상 회복 효과와 잔여 지연을 기록한다.

## 실행 및 승인

Action, 확인된 담당자·목표일과 검토·승인 상태를 남긴다. Recovery Schedule과 승인된 Baseline 변경 이력을 분리한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
