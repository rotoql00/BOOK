# Obsidian CLI Reference

| 항목 | 기록 |
|---|---|
| 원문 URL | https://help.obsidian.md/cli |
| 공식 문서 제목 | Obsidian CLI |
| 웹 열람일 | 2026-12-09 (Asia/Seoul) |
| Defuddle 수집일 | 2026-12-09 (Asia/Seoul) |
| Defuddle 상태 | PASS · 0.19.13, 종료 코드 0, Markdown 본문 32,631자 |

## 공식 웹 문서 열람 요약

Obsidian CLI는 데스크톱 앱과 연동해 Vault 작업을 터미널에서 수행한다. 공식 문서에는 CLI 등록 절차, Vault 대상 지정, 검색과 파일 조회, Bases 쿼리 명령이 설명돼 있다. Vault를 지정하는 인자는 명령 앞에 배치한다. [Obsidian CLI 공식 문서](https://help.obsidian.md/cli)

## Defuddle 실제 추출 결과

`defuddle.cmd parse https://help.obsidian.md/cli --md --json`에서 제목 `Obsidian CLI` 및 Markdown 본문을 확인했다. 추출본의 도입부는 앞서 웹에서 확인한 CLI 용도, 설치 및 등록, 데스크톱 앱 연동을 뒷받침한다. 아래 EPOD 사례는 이 Vault에서 실행한 검증 결과다.

## EPOD 활용 사례

Codex-Lab을 대상으로 Activity ID를 검색하고, 선행작업 링크와 역링크를 확인하며, 각 Bases View의 항목 수를 CSV 집계와 대조할 수 있다. 실제 검색에서 EPOD_20030과 이를 선행작업으로 참조하는 EPOD_20040이 반환됐다. 역링크 조회에는 후속 Activity, Dashboard 및 Canvas가 표시됐으며, Bases 5개 View의 조회 건수는 CSV 기준 기대값과 일치했다.

## 관련 공식 문서

- [Bases 구문](https://help.obsidian.md/bases/syntax)
