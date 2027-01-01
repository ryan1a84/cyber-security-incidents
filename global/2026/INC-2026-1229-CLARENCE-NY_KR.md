# [사고 기록] 클래런스 타운 (뉴욕주, 미국)

> 한 줄 요약: 전·현직 직원 사회보장번호·계좌 정보 유출 가능성, 인원 미공개. 인사·급여 시스템 랜섬웨어 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1229-CLARENCE-NY |
| 대상 | 클래런스 타운 (뉴욕주, 미국) |
| 구분 | 해외 |
| 발생일 | 7.27 탐지 |
| 공개일 | 12.29 |
| 유형 | 랜섬웨어 |
| 피해 | 전·현직 직원 사회보장번호·계좌 정보 유출 가능성, 인원 미공개 |
| 원인 | 인사·급여 시스템 랜섬웨어 공격, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 7.27: 공격을 찾아 인사·급여 시스템을 껐습니다. [보도]
- 10월: 그 시스템에 직원 개인정보가 있었다고 판단했습니다. [보도]
- 12월: 홈페이지에 공지하고 우편으로 알리고 있습니다. 공지 날짜가 없어 확인된 첫 보도일(12.29)을 공개일로 적었습니다. [추정]

## 2. 공격 기법

- 타운 대표는 공격자가 유럽에서 접속했다고 했습니다. 침투 방법은 미공개입니다. [보도] ([WKBW, Town of Clarence warns employees (2026.12)](https://www.wkbw.com/news/local-news/northtowns/town-of-clarence-warns-employees-of-potential-data-breach-following-ransomware-attack))
- 찾아본 곳: WKBW, StatusPages.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 인사·급여 서버로 가는 원격 접속에 MFA를 켭니다.
- **통지:** 유출 대상자 파악이 늦어지면 먼저 전 직원에게 가능성을 알립니다.

## 참고 자료

- WKBW, Town of Clarence warns employees (2026.12): https://www.wkbw.com/news/local-news/northtowns/town-of-clarence-warns-employees-of-potential-data-breach-following-ransomware-attack

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
