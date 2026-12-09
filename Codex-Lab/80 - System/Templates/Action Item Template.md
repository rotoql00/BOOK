---
id:
type: "action"
scope:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
status: "open"
related: []
---

# {{title}}

회의·점검에서 합의한 개별 후속 조치를 추적한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 조치 및 완료 증빙

수행할 조치, 검수 방법, 근거 회의나 문제를 기록한다.

## 인계

담당과 기한이 확인된 경우에만 owner와 due를 입력한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
