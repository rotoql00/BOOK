---
id:
type: "meeting"
scope:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
related: []
---

# {{title}}

회의에서 다룬 사실과 후속 기록의 출처를 남긴다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 회의 맥락

일시, 안건, 확인된 참석자와 자료를 기록한다.

## 논의 결과

합의 내용과 보류 사유를 안건별로 기록한다.

## 회의에서 파생된 기록

Action · Issue · Risk · Decision 원천 노트를 related로 연결한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
