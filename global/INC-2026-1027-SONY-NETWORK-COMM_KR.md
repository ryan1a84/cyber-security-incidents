# [사고 기록] 소니 네트워크 커뮤니케이션즈 (So-net·plala, 일본)

> 한 줄 요약: 소니 계열 ISP 고객 250만 명 이상 정보 탈취. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1027-SONY-NETWORK-COMM |
| 대상 | 소니 네트워크 커뮤니케이션즈 (So-net·plala, 일본) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 10.27 |
| 유형 | 정보 유출 |
| 피해 | 고객 250만 명 이상 정보 탈취 |
| 원인 | 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 소니 계열 인터넷 서비스 사업자 소니 네트워크 커뮤니케이션즈가 10월 27일 250만 명 이상의 정보가 탈취됐다고 밝혔습니다 [공식].
- 사고는 10월 초에 일어났고, 같은 시기 일본에선 JAL·버거킹 재팬·캡콤 등 대형 유출이 잇따라 총리가 긴급 대책을 지시했습니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 유출 항목과 침투 방법은 보도에 나오지 않았습니다. [보도] ([The Record, Japan Airlines warns of data breach as country grapples with multiple cyber incidents (2026.10.28)](https://therecord.media/japan-airlines-warns-of-breach-country-grapples-with-incidents))
- 찾아본 곳: The Record 일본 사고 종합 보도(회사 원문 공지는 열지 못함).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 회원 DB에 닿는 외부 서비스와 관리자 접근 경로부터 점검합니다.
- **대량 반출:** 회원 DB 대량 조회·반출을 탐지하는 경보를 둡니다.

## 참고 자료

- The Record, Japan Airlines warns of data breach as country grapples with multiple cyber incidents (2026.10.28): https://therecord.media/japan-airlines-warns-of-breach-country-grapples-with-incidents

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
