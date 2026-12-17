# [사고 기록] Revolve (패션 이커머스, 미국)

> 한 줄 요약: 결제정보를 저장한 고객 계정에서 자동화 수단으로 카드번호를 빼감. 텍사스에서만 12.7만 명.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1029-REVOLVE |
| 대상 | Revolve (패션 이커머스, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 10.29 |
| 유형 | 정보 유출 |
| 피해 | 저장 카드번호·유효기간 유출, 텍사스 12.7만 명 |
| 원인 | 저장 결제정보 계정을 자동화 수단으로 조회 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 패션 쇼핑몰 Revolve가 SEC 8-K로 결제카드 정보 탈취를 공시했습니다 [공식].
- 이름·연락처·카드번호·유효기간이 새 나갔고, 텍사스 127,200명, 버몬트 1,328명이 신고됐습니다. 전체 규모는 공개하지 않았습니다 [공식].
- 운영 차질과 큰 재무 영향은 없을 것으로 봤습니다 [공식].

## 2. 공격 기법

- 초기 조사 결과 공격자가 '자동화된 수단'으로 결제정보를 저장한 고객 계정에서 데이터를 가져갔습니다. [공식] ([The Record, Fashion retailer Revolve says hackers stole payment card information (2026.10.30)](https://therecord.media/resolve-fashion-retailer-data-breach-payment-cards))
- 공격 시점과 자동화 수단의 정체(크리덴셜 스터핑 여부 등)는 밝히지 않았습니다. [보도] ([The Record, Fashion retailer Revolve says hackers stole payment card information (2026.10.30)](https://therecord.media/resolve-fashion-retailer-data-breach-payment-cards))

## 3. 재발 방지 점검 포인트

- **고객 로그인:** 자동화 로그인(크리덴셜 스터핑)을 봇 탐지·로그인 시도 제한으로 막습니다. (추정 경로 기준)
- **저장 카드:** 저장 카드 화면에선 번호 전체를 돌려주지 않고 토큰만 쓰게 합니다.
- **더 일찍 잡기:** 여러 계정의 결제정보 조회가 몰리면 경보를 띄웁니다.

## 참고 자료

- The Record, Fashion retailer Revolve says hackers stole payment card information (2026.10.30): https://therecord.media/resolve-fashion-retailer-data-breach-payment-cards

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
