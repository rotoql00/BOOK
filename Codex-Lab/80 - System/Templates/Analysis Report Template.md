---
id:
type: "analysis"
scope:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
record_kind: "analysis-report"
related: []
---

# {{title}}

검토 질문에 대한 분석 결과와 근거를 추적한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 입력과 방법

원본 식별자, 범위, 가정, 비교 기준과 제외 항목을 작성한다.

## 결과와 한계

관측·해석·미검증 조건을 구분하고 Issue 및 Risk 원천 기록을 연결한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
