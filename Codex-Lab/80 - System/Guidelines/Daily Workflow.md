# 일상 업무 절차

| 시점 | 해야 할 일 | 확인할 결과 |
|---|---|---|
| 업무 시작 | [[00 - Home/Global Home]]에서 환경을 확인한다. 시범 업무는 [[00 - Home/Test Dashboard]]에서 당일·이번 주·초과·미결을 조회한다. | 우선순위와 실제 기한, 미확정 담당 |
| 회의 전후 | 프로젝트·본사 소유를 먼저 정한다. [[Operations Workflow]]의 회의 절차로 원문과 기존 Action을 대조한다. | 중복 없는 원천 노트와 근거 링크 |
| 기록 생성 | [[Record Authoring Guide]]에서 유형과 서식을 선택하고 key를 고정한다. create Dry Run 후 승인 범위만 --apply 한다. | 발급 ID, 결과 경로, 재실행 existing |
| 진행 중 | 상태·담당·기한 변경은 기존 노트의 근거와 해시를 확인해 반영한다. 공정표 Revision·Data Date와 보고 기준일을 분리한다. | 변경 사유·updated·다음 조치 |
| 업무 종료 | `python -B '80 - System/Scripts/work_records.py' audit`를 실행한다. 필요 시 --engine으로 실제 표를 대조한다. | FAIL의 대상과 조치, 검사하지 않은 범위 |
| 주간·월말 | Portfolio의 소유 기록·본사 지원과 최근 업데이트를 구분해 보고한다. [[Backup and Recovery Guide]]에 따라 백업 시점을 확인한다. | 보고 기준일, 대상, 원천 View와 미결 인계 |
