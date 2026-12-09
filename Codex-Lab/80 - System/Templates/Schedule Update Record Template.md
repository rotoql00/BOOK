---
id:
type: "report"
scope: "project"
project_id:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
record_kind: "schedule-update"
related: []
---

# {{title}}

공식 Update의 식별·발행 정보와 주요 변동을 추적한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 공식 원본

Project ID, 공식 원본 참조, Revision, Data Date, Baseline Reference를 확인한다.

## 계산 조건

Schedule Calculation Options와 Calendar, 비교에 사용한 이전 Revision을 기록한다.

## 변동

신규·삭제 Activity, 주요 Milestone 이동, Critical Path 변화와 원인을 기록한다.

## 발행 및 검토

승인·발행 상태, Issue · Risk · Analysis 원천 기록을 연결한다. 공식 파일은 P6/OPC에서 관리한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
