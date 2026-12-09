---
{{ activity_id | yaml_property:"activity_id" }}
{{ activity_name | yaml_property:"activity_name" }}
{{ system | yaml_property:"system" }}
{{ status | yaml_property:"status" }}
progress: {{ progress }}
{% if predecessor %}
predecessor: "[[Integration-Test/03 - Activities/{{ predecessor }}]]"
{% else %}
predecessor: null
{% endif %}
tags:
  - integration-test/epod
---
# {{ activity_id }} · {{ activity_name }}

## Activity Information

- System · {{ system }}
- Status · {{ status }}

## Description

가상 EPOD 시나리오의 {{ activity_name }} 단계다.

## Predecessor

{% if predecessor %}
[[Integration-Test/03 - Activities/{{ predecessor }}]] (FS)
{% else %}
없음 (시작 작업)
{% endif %}

## Progress

{{ progress }}%

## Remarks

가상 테스트 데이터. 진도는 CSV 입력값을 사용한다.
