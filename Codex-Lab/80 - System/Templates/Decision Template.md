---
id:
type: "decision"
scope:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
status: "proposed"
related: []
---

# {{title}}

선택지, 결정 권한과 판단 근거를 보존한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 결정 요청

선택지, 제약과 결정이 필요한 이유를 작성한다.

## 판단 근거 및 결과

근거를 related에 연결한다. 결정자·결정일·승인 문구는 확인 후 기입한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
