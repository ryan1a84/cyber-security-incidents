# [사고 기록] 웨스트 파마슈티컬 서비스 (의약품 포장재, 미국)

> 한 줄 요약: 랜섬웨어로 데이터 유출·암호화, 전 세계 생산·출하 차질. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0511-WEST-PHARMA |
| 대상 | 웨스트 파마슈티컬 서비스 (의약품 포장재, 미국) |
| 구분 | 해외 |
| 발생일 | 5.4 |
| 공개일 | 5.11 |
| 유형 | 랜섬웨어 |
| 피해 | 데이터 유출·시스템 암호화, 글로벌 생산·출하 차질 |
| 원인 | 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 주사제 포장재 업체 웨스트 파마슈티컬이 5월 11일 SEC 8-K로 랜섬웨어 피해를 공개했습니다 [공식]. 전 세계 시스템을 내리면서 여러 공장의 생산·입출고가 멈췄습니다 [공식].

## 2. 공격 기법

- 5월 4일 침입을 처음 탐지해 사고 대응에 들어갔고, 5월 7일 중대 사고로 판단했습니다. [공식] ([StockTitan, West Pharmaceutical Services 8-K (2026.05.11)](https://www.stocktitan.net/sec-filings/WST/8-k-west-pharmaceutical-services-inc-reports-material-event-121ed3e9725b.html))
- 일부 데이터가 외부로 빠져나갔고 일부 시스템이 암호화됐습니다. [공식] ([StockTitan, West Pharmaceutical Services 8-K (2026.05.11)](https://www.stocktitan.net/sec-filings/WST/8-k-west-pharmaceutical-services-inc-reports-material-event-121ed3e9725b.html))
- 차단을 위해 전 세계 시스템을 선제로 내렸고, 핵심 업무 시스템은 복구했지만 일부 사이트 생산·출하는 복구 중이었습니다. [공식] ([StockTitan, West Pharmaceutical Services 8-K (2026.05.11)](https://www.stocktitan.net/sec-filings/WST/8-k-west-pharmaceutical-services-inc-reports-material-event-121ed3e9725b.html))
- 팔로알토 Unit 42를 대응 업체로 불렀고, 유출 사이트에 이름이 올라오지는 않았습니다. [보도] ([Industrial Cyber, Ransomware attacks on West Pharmaceutical and Foxconn (2026.05.14)](https://industrialcyber.co/manufacturing/ransomware-attacks-on-west-pharmaceutical-and-foxconn-highlight-growing-cyber-risks-to-manufacturing-sector/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: SEC 8-K(StockTitan 사본), Industrial Cyber.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 접속 장비(VPN·원격 접속)와 관리자 계정부터 점검합니다.
- **생산망 분리:** 업무망 침해 때 생산·출하 시스템을 따로 돌릴 수 있게 망과 계정을 나눠 둡니다.

## 참고 자료

- StockTitan, West Pharmaceutical Services 8-K (2026.05.11): https://www.stocktitan.net/sec-filings/WST/8-k-west-pharmaceutical-services-inc-reports-material-event-121ed3e9725b.html
- Industrial Cyber, Ransomware attacks on West Pharmaceutical and Foxconn (2026.05.14): https://industrialcyber.co/manufacturing/ransomware-attacks-on-west-pharmaceutical-and-foxconn-highlight-growing-cyber-risks-to-manufacturing-sector/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
