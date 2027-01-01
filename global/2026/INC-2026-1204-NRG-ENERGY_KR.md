# [사고 기록] NRG Energy (전력·에너지, 미국)

> 한 줄 요약: 고객·잠재 고객 이름·주소·생년월일(인원 미공개). 불법 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1204-NRG-ENERGY |
| 대상 | NRG Energy (전력·에너지, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.4 |
| 유형 | 정보 유출 |
| 피해 | 고객·잠재 고객 이름·주소·생년월일(인원 미공개) |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 북미 고객 약 800만 명을 둔 전력 회사 NRG Energy가 SEC 공시로 고객 정보 탈취를 밝혔습니다 [공식].
- 발전 설비와 고객 서비스는 영향이 없었고, 회사는 중대한 영향을 예상하지 않는다고 했습니다 [공식].

## 2. 공격 기법

- 12월 4일 SEC 공시로 고객·잠재 고객 일부의 이름·주소·생년월일이 유출됐을 수 있다고 밝혔고, 금융정보 등 민감정보 유출 증거는 없다고 했습니다. [공식] ([SecurityWeek, US Power Giant NRG Reveals Customer Data Theft (2026.12)](https://www.securityweek.com/us-power-giant-nrg-reveals-customer-data-theft/))
- 공시 며칠 전인 11월 30일 LockBit이 자회사 Direct Energy를 유출 사이트에 올렸지만, 공시엔 랜섬웨어나 Direct Energy 언급이 없어 두 건의 관련성은 확인되지 않았습니다. [보도] ([SecurityWeek, US Power Giant NRG Reveals Customer Data Theft (2026.12)](https://www.securityweek.com/us-power-giant-nrg-reveals-customer-data-theft/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: SecurityWeek(SEC 공시 인용), Privacy Guides 주간 정리. [보도] ([SecurityWeek, US Power Giant NRG Reveals Customer Data Theft (2026.12)](https://www.securityweek.com/us-power-giant-nrg-reveals-customer-data-theft/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객 DB에 닿는 외부 경로와 자회사 시스템의 접근 권한을 함께 점검합니다.
- **자회사 유출 주장:** 자회사 이름이 유출 사이트에 오르면 그룹 차원에서 바로 침해 여부를 확인하는 절차를 둡니다.

## 참고 자료

- SecurityWeek, US Power Giant NRG Reveals Customer Data Theft (2026.12.7): https://www.securityweek.com/us-power-giant-nrg-reveals-customer-data-theft/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
