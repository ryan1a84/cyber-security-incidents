# [사고 기록] 유레일 Eurail B.V. (네덜란드)

> 한 줄 요약: 여행객 30.9만 명 여권번호 등 유출. 고객 DB 침입, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0110-EURAIL |
| 대상 | 유레일 Eurail B.V. (네덜란드) |
| 구분 | 해외 |
| 발생일 | 2025.12.26 |
| 공개일 | 1.10 |
| 유형 | 정보 유출 |
| 피해 | 30.9만 명 여권번호·IBAN·건강정보 등 유출 |
| 원인 | 고객 DB 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 유럽 철도 패스 운영사 유레일(Eurail B.V.)이 1월 10일 시스템 침해로 고객 데이터에 무단 접근이 있었다고 발표했습니다 [공식]. 이후 미국 오리건주 신고에서 30만 8,777명으로 확정했습니다 [보도].

## 2. 공격 기법

- 1월 10일 '시스템 침해로 고객 데이터 무단 접근'이 있었다고 공지했습니다. [공식] ([Interrail, Data security incident (Eurail B.V. 공지) (2026.1.10)](https://www.interrail.com/en/about-us/press-room/interrail-news))
- 2025년 12월 26일 네트워크에서 파일이 무단 반출됐습니다. [보도] ([BleepingComputer, Eurail says December data breach impacts 300,000 individuals (2026.4)](https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/amp/))
- 2월 공지 기준 유출 항목은 이름·여권 정보·신분증번호·IBAN·건강정보·연락처였고, EU 집행위는 DiscoverEU 참가자 건강정보 노출 가능성을 경고했습니다. [보도] ([BleepingComputer, Eurail says December data breach impacts 300,000 individuals (2026.4)](https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/amp/))
- 공격자는 텔레그램에 샘플을 올리고 다크웹에서 팔려 했습니다. [보도] ([BleepingComputer, Eurail says December data breach impacts 300,000 individuals (2026.4)](https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/amp/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: 유레일·인터레일 공지, BleepingComputer, Privacy Guides 주간 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 여권·신분증 정보가 든 고객 DB로 가는 접근 경로와 대용량 반출 경로를 점검합니다.
- **보관 최소화:** 여행이 끝난 고객의 여권·건강정보는 보관 기한을 정해 지웁니다.

## 참고 자료

- Interrail, Data security incident (Eurail B.V. 공지) (2026.1.10): https://www.interrail.com/en/about-us/press-room/interrail-news
- BleepingComputer, Eurail says December data breach impacts 300,000 individuals (2026.4): https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/amp/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
