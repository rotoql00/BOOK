---
id:
type: "report"
scope: "project"
project_id:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
record_kind: "commissioning-record"
related: []
---

# {{title}}

시운전의 진입 조건, 시험 증빙과 수락 근거를 추적한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 대상과 진입 조건

System, Equipment, Location, Commissioning Level, Prerequisites 및 Predecessors를 기입한다.

## 시험 및 수락

프로젝트 승인 기준의 Acceptance Criteria Reference, Test Status와 Test Evidence를 기록한다.

## 잔여 사항

Issues, Punch Items, 재시험 조건 및 후속 Action을 연결한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
