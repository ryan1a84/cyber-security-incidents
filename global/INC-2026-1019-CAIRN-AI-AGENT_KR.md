# [사고 기록] Cairn AI 에이전트 웹 공격 (미국·캐나다·호주·일본)

> 한 줄 요약: 100개 이상 기업 웹사이트 침해. AI 에이전트로 웹 취약점을 자동 탐색해 웹셸 설치.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1019-CAIRN-AI-AGENT |
| 대상 | Cairn AI 에이전트 웹 공격 (미국·캐나다·호주·일본) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 10.19 |
| 유형 | 침해 캠페인 |
| 피해 | 100개 이상 기업 웹사이트 침해 |
| 원인 | AI 에이전트로 SQL 인젝션·업로드·인증 우회 자동 탐색, 웹셸 설치 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 10월 19일 로이터 보도로 오픈소스 AI 에이전트 플랫폼 Cairn을 악용한 대규모 웹 공격이 알려졌습니다. John Deere·SharkNinja·Cummins 등 100개 이상 기업이 뚫렸습니다 [보도].
- 보안업체 NorForge가 공격자가 노출해 둔 Cairn 관리 패널을 분석해 공격 그룹 3개를 찾았습니다 [보도].
- 가장 큰 중국어권 그룹은 대시보드 14개에서 1,100개 이상 공격 프로젝트를 돌리며 미국·일본·호주 전자상거래·결제 시스템을 노렸습니다 [보도].

## 2. 공격 기법

- AI 에이전트가 SQL 인젝션, 안전하지 않은 파일 업로드, 역직렬화, 인증 우회, SSTI를 자동으로 시도했습니다. [보도] ([Dark Reading, AI Pen-Test Tool Cairn Abused to Automate Massive Attack Spree (2026.10.20)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-abuse-ai-pen-test-tool-cairn))
- 일부 작업에는 웹셸을 심어 지속 접근을 확보하라는 지시가 들어 있었습니다. [보도] ([Dark Reading, AI Pen-Test Tool Cairn Abused to Automate Massive Attack Spree (2026.10.20)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-abuse-ai-pen-test-tool-cairn))
- 트래픽 순으로 표적을 고르고 Playwright로 미리 확인한 뒤 Cairn에 넘겼습니다. 성공률은 약 10%였습니다. [보도] ([SecurityWeek, AI Platform Cairn Abused to Hack Over 100 Organizations (2026.10.20)](https://www.securityweek.com/ai-platform-cairn-abused-to-hack-over-100-organizations/))
- 작업 하나에 드는 비용은 평균 약 5달러로 추정됐습니다. [보도] ([Dark Reading, AI Pen-Test Tool Cairn Abused to Automate Massive Attack Spree (2026.10.20)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-abuse-ai-pen-test-tool-cairn))

## 3. 재발 방지 점검 포인트

- **웹 애플리케이션:** 업로드·인증·입력값 검증 취약점을 정기 점검하고 자동화 공격 패턴을 WAF로 막습니다. (추정 경로 기준)
- **웹셸 탐지:** 웹 루트의 새 스크립트 파일과 비정상 업로드를 감시합니다.
- **결제·관리자 페이지:** 페이지 변경을 무결성 검사로 잡습니다.

## 참고 자료

- SecurityWeek, AI Platform Cairn Abused to Hack Over 100 Organizations (2026.10.20): https://www.securityweek.com/ai-platform-cairn-abused-to-hack-over-100-organizations/
- Dark Reading, AI Pen-Test Tool Cairn Abused to Automate Massive Attack Spree (2026.10.20): https://www.darkreading.com/cyberattacks-data-breaches/hackers-abuse-ai-pen-test-tool-cairn

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
