---
id:
type: "issue"
scope:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
status: "open"
related: []
---

# {{title}}

이미 발생한 문제의 증거와 해소 과정을 추적한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 발생 및 확인

발생일, 관측 사실, 근거와 영향 범위를 기록한다.

## 해소

조치 원천 노트, 해소 증빙과 잔여 영향을 연결한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
