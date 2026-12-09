---
id:
type: "report"
scope:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
record_kind: "monthly-report"
related: []
---

# {{title}}

월 마감 기준 실적과 전망의 변경 근거를 남긴다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 마감 기준

대상 월, 보고 기준일, 자료의 집계 범위와 승인 상태를 기록한다.

## 월간 비교

전월 대비 변화, 주요 이정표 전망, 의사결정 요청과 원천 기록을 연결한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
