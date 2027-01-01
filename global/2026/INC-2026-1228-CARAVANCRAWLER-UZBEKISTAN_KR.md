# [사고 기록] CaravanCrawler AI 에이전트의 우즈베키스탄 정부·금융·통신 침투 (우즈베키스탄)

> 한 줄 요약: 37개 시스템 접근 기록(1개는 허니팟), 키·운영 데이터 노출. AI 에이전트로 전국 스캔 뒤 미패치·기본 비밀번호·무인증 서비스 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-CARAVANCRAWLER-UZBEKISTAN |
| 대상 | CaravanCrawler AI 에이전트의 우즈베키스탄 정부·금융·통신 침투 (우즈베키스탄) |
| 구분 | 해외 |
| 발생일 | 10.12 |
| 공개일 | 12.28 |
| 유형 | 침해 캠페인 |
| 피해 | 37개 시스템 접근 기록(1개는 허니팟), 키·운영 데이터 노출 |
| 원인 | AI 에이전트로 전국 스캔 뒤 미패치·기본 비밀번호·무인증 서비스 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 10.12~10.13: 공격자가 약 16시간 동안 우즈베키스탄 IPv4 대역 224개를 훑어 호스트 9,378개를 찾았습니다. [보도]
- 정부·금융·통신·호스팅·기업 시스템에 접근했습니다. 기관 이름은 가려져 있습니다. [보도]
- 수치는 공격 도구가 남긴 기록입니다. Group-IB가 열려 있던 공격자 서버에서 확보했습니다. [보도]

## 2. 공격 기법

- 오픈소스 AI 모의해킹 도구 PentestCode가 쓰였습니다. 새 취약점은 없었습니다. [보도] ([Group-IB, CaravanCrawler 분석 (2026.12.28)](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/))
- Exchange ProxyShell, Check Point CVE-2024-24919, Jenkins CVE-2024-23897, Zimbra CVE-2025-68645, 기본 비밀번호, 무인증 Redis·MongoDB·Consul이 통로였습니다. [보도] ([Group-IB, CaravanCrawler 분석 (2026.12.28)](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/))
- 에이전트는 훔친 계정을 정부·은행 포털에 넣어 보라는 지시를 거부했습니다. 공격자가 Exchange만 노리라고 바꾸자 따랐습니다. [보도] ([Group-IB, CaravanCrawler 분석 (2026.12.28)](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/))
- 찾아본 곳: Group-IB 분석, 보안뉴스.

## 3. 재발 방지 점검 포인트

- **노출 자산:** 공개된 지 오래된 취약점부터 막습니다. AI 스캔은 나라 전체를 하루 안에 훑습니다.
- **데이터 서비스:** Redis·MongoDB·Consul을 인터넷에서 내리고 인증을 켭니다.

## 참고 자료

- Group-IB, CaravanCrawler 분석 (2026.12.28): https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/
- 보안뉴스, AI 에이전트로 16시간 만에 국가 전체 스캔 (2026.12.29): https://www.boannews.com/news/articleView.html?idxno=148297

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
