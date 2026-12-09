---
id:
type: "report"
scope:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
record_kind: "weekly-report"
related: []
---

# {{title}}

한 주의 변동과 보고 시점의 미결사항을 전달한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 보고 범위

대상 주간의 시작·끝과 report_date를 기록한다.

## 주간 변동

주요 실적, 다음 주 계획, 주의 사항과 원천 기록을 연결한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
