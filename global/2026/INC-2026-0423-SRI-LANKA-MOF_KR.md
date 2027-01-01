# [사고 기록] 스리랑카 재무부 (스리랑카)

> 한 줄 요약: 호주에 줄 지급금 250만 달러 탈취. 재무부 시스템 해킹, 수법 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0423-SRI-LANKA-MOF |
| 대상 | 스리랑카 재무부 (스리랑카) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.23 |
| 유형 | 금전 탈취 |
| 피해 | 호주 지급금 250만 달러 가로채기 |
| 원인 | 대외자원국 시스템 해킹, 수법 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 스리랑카 재무부가 대외자원국 시스템 해킹으로 2026년 1월 호주에 보낼 외화 지급금 250만 달러를 잃었다고 밝혔습니다 [공식]. 국가기관 해킹 피해로는 사상 최대 금액입니다 [보도].

## 2. 공격 기법

- 재무부는 대외자원국(ERD) 컴퓨터 시스템이 뚫려 2026년 1월 외화 지급 건에서 250만 달러를 잃었다고 밝혔습니다. [공식] ([Daily FT, Treasury officially responds: Claims hackers behind theft of funds (2026.4.23)](https://www.ft.lk/front-page/Treasury-officially-responds-Claims-hackers-behind-theft-of-funds/44-791018))
- 재무부 차관은 이메일 서버 침입 시도를 먼저 알아챘고, 조사 중 호주에 줄 상환금이 사라진 것을 확인했다고 설명했습니다. [공식] ([Dawn (AFP), Hackers steal $2.5m from Sri Lankan finance ministry (2026.4.24)](https://www.dawn.com/news/1994544))
- 공공부채관리실 간부 4명이 직무 정지됐습니다. [보도] ([Dawn (AFP), Hackers steal $2.5m from Sri Lankan finance ministry (2026.4.24)](https://www.dawn.com/news/1994544))
- SLCERT·경찰 사이버수사과·CID·중앙은행 금융정보분석원(FIU)에 신고했습니다. [공식] ([Daily FT, Treasury officially responds: Claims hackers behind theft of funds (2026.4.23)](https://www.ft.lk/front-page/Treasury-officially-responds-Claims-hackers-behind-theft-of-funds/44-791018))
- 침투 방법·취약점 종류는 미공개
- 찾아본 곳: Daily FT, Dawn(AFP) 보도. 돈을 빼돌린 방식(수취 계좌 변경 등)도 공개되지 않음

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 해외 지급 지시가 오가는 이메일 계정과 지급 시스템 접근 권한부터 점검합니다.
- **지급 검증:** 수취 계좌가 바뀐 해외 지급은 별도 경로(전화·공문)로 상대 기관에 다시 확인합니다.

## 참고 자료

- Daily FT, Treasury officially responds: Claims hackers behind theft of funds (2026.4.23): https://www.ft.lk/front-page/Treasury-officially-responds-Claims-hackers-behind-theft-of-funds/44-791018
- Dawn (AFP), Hackers steal $2.5m from Sri Lankan finance ministry (2026.4.24): https://www.dawn.com/news/1994544

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
