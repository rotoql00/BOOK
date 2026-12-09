# EPOD Project Dashboard

가상 데이터센터 EPOD 설치부터 L4 기능 성능 테스트(FPT)까지, 하나의 CSV를 입력으로 Activity 문서, 관리대장, 선후행 관계 및 CLI 조회를 연결하는 테스트다.

## CSV 기준 진도 스냅샷

2026-12-09 테스트 입력 집계. 이 수치는 CSV에서 계산한 정적 값이다.

| 전체 | Completed | In Progress | Not Started | 단순 평균 |
|---:|---:|---:|---:|---:|
| 6 | 2 | 1 | 3 | 43.33% |

Activity 6개에 동일 가중치를 적용했다. 가상 데이터이며 공식 작업 일정과 Commissioning 기준은 해당 프로젝트의 승인 문서를 따른다.

## 관리 자료

- [[Integration-Test/04 - Bases/Activity Register.base|Activity Register]]
- [[Integration-Test/05 - Canvas/EPOD Commissioning Logic.canvas|Commissioning Logic Canvas]]
- [[Integration-Test/06 - Knowledge/Obsidian CLI Reference|Obsidian CLI 기술자료]]
- [[Integration-Test/07 - Reports/Integration Test Report|통합 테스트 보고서]]

## Activity 목록

Canvas 색상은 녹색(완료), 노란색(진행 중), 회색(미착수)이다.

- [[Integration-Test/03 - Activities/EPOD_20010|EPOD_20010 · EPOD Installation]]
- [[Integration-Test/03 - Activities/EPOD_20020|EPOD_20020 · Electrical Connection]]
- [[Integration-Test/03 - Activities/EPOD_20030|EPOD_20030 · L2 Inspection]]
- [[Integration-Test/03 - Activities/EPOD_20040|EPOD_20040 · Energization]]
- [[Integration-Test/03 - Activities/EPOD_20050|EPOD_20050 · L3 Startup]]
- [[Integration-Test/03 - Activities/EPOD_20060|EPOD_20060 · L4 FPT]]

## 업무 흐름

```mermaid
flowchart LR
    CSV["Activity CSV"] --> Knap["Knap 배치 생성"]
    Knap --> Notes["Activity Markdown 및 Properties"]
    Notes --> Base["Bases 상태별 관리대장"]
    Notes --> Canvas["Canvas FS 선후행 표현"]
    Notes --> CLI["Obsidian CLI 조회"]
    Source["공식 Obsidian CLI 문서"] --> Defuddle["Defuddle 추출"]
    Defuddle --> Knowledge["CLI 기술자료"]
    Base --> MOC["Dashboard 및 검증 보고서"]
    Canvas --> MOC
    CLI --> MOC
    Knowledge --> MOC
```
