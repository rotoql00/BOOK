# Project Workspace Template

필수 구조는 프로젝트 대표 노트, 프로젝트 대시보드 및 Records/다. 선택 모듈은 승인된 항목만 프로젝트 루트 아래에 생성한다.

## 유형

- General Project
- Project Controls
- Data Center
- Commissioning
- Software Development
- Research & Consulting

## 모듈

- Contract & Scope — 계약 범위와 변경
- Project Controls — 공정 및 비용 통제
- Schedule & Progress — 일정과 진도
- Delay & Recovery — 지연과 회복
- Engineering — 설계 검토
- Procurement — 조달과 납기
- Construction — 시공과 현장 기록
- Commissioning — 시운전 관리
- Systems & Testing — 시스템별 시험
- Turnover — 인도 기록
- Reporting — 정기 보고
- Requirements & Design — 요구사항과 설계
- Releases — 버전과 배포
- Research & Analysis — 조사와 분석
- Attachments — 프로젝트 첨부
- Archive — 종료 기록

[[Project]] 및 [[Project Dashboard]]를 생성기가 렌더링한다.

## 유형별 선택 기준

모든 유형은 대표 노트·Dashboard·Records로 시작할 수 있다. 아래 모듈에서 필요한 항목만 생성 명령에 전달한다. Attachments 및 Archive도 필요할 때 선택한다.

| 프로젝트 유형 | 선택 후보 | 판단 기준 |
|---|---|---|
| General Project | Contract & Scope, Reporting | 계약 경계와 정기 보고가 필요한 경우 |
| Project Controls | Project Controls, Schedule & Progress, Delay & Recovery, Reporting | 일정 갱신·비교, 지연 분석 및 회복안 관리 |
| Data Center | Engineering, Procurement, Construction, Commissioning | 설계·조달·시공 인터페이스와 시운전 인계 |
| Commissioning | Commissioning, Systems & Testing, Turnover | 시스템 시험 증빙과 인도 조건 추적 |
| Software Development | Requirements & Design, Releases | 요구사항 추적과 릴리스 단위 인계 |
| Research & Consulting | Research & Analysis, Reporting | 조사 근거 및 자문 결과 제출 |
