---
id:
type: "activity"
scope: "project"
project_id:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
status: "planned"
related: []
---

# {{title}}

공식 공정표 작업과 현장 해석을 연결한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 공식 작업 식별

source_activity_id, source_wbs_id와 공정표 버전을 확인한다.

## 작업 논리

선행·후행 작업, Calendar, 산출물을 기록한다. 후속 업무 지시는 Action으로 연결한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
