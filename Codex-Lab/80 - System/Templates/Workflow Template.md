---
id:
type: "workflow"
scope: "shared"
environment: "test"
created: "{{date:YYYY-MM-DD}}"
related: []
---

# {{title}}

반복 업무의 입력과 인계를 재현할 수 있게 기록한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 시작 조건

요청 주체, 필요한 입력, 전제 조건을 적는다.

## 절차

수행자별 단계, 분기·예외, 완료 증빙과 인계 대상을 기록한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
