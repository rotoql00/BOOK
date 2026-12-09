---
id:
type: "analysis"
scope: "project"
project_id:
environment: "test"
created: "{{date:YYYY-MM-DD}}"
record_kind: "schedule-health-check"
related: []
---

# {{title}}

공정표의 데이터 품질과 승인된 프로젝트 요건을 대조한다.

발급한 id와 소유 영역을 확인한다. 프로젝트 소유 기록에는 project_id를 입력한다.

## 검토 입력

공식 공정표 버전, Data Date, 대상 Activity 수, 모집단과 제외 기준을 기록한다.

## 판정 기준

승인된 프로젝트 기준·출처·예외와 일반 참고 기준을 별도로 작성한다.

## 검토표

항목별 기준, 분모, 위반 건수, 대상 ID, 예외, 판정 근거를 기입한다.

| 항목 | 승인 기준 / 참고 | 분모 · 결과 · 예외 | 근거 Activity |
|---|---|---|---|
| Missing Logic | | | |
| Open Ends | | | |
| Relationship Types | | | |
| Lag / Lead | | | |
| Constraints | | | |
| Long Duration | | | |
| Negative Float | | | |
| Out-of-Sequence Progress | | | |
| Calendar | | | |
| 기타 프로젝트 요건 | | | |

## 보완 및 재검토

후속 Action, 재점검 범위와 미확인 입력을 연결한다.

## 관련 기록과 후속 조치

원천 노트는 related 목록에 연결한다. 출처는 source에 식별자를 쓰고, 후속 조치의 현재 상태는 해당 Action에서 확인한다.

## 변경 이력

작성일은 created에 기록한다. 변경 시 updated와 변경 이유를 남긴다.
