---
id:
type: "analysis"
scope: "project"
project_id:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
record_kind: "delay-analysis"
related: []
---

# {{title}}

지연 사건의 확인 근거와 일정에 미치는 영향을 평가한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 사건

원인, 발생일·확인일, 영향 Activity와 선후행 관계를 기록한다.

## 영향 평가

분석 시점, Baseline·Update 버전, Calendar, Delay Fragnet 참조, Critical Path·Milestone 영향과 한계를 기록한다.

## 대응 검토

Mitigation, Recovery Plan, 예상 회복 효과와 잔여 지연의 근거를 구분한다.

## 검토 및 승인

확인된 담당·목표일·검토자·승인 상태를 기록한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
