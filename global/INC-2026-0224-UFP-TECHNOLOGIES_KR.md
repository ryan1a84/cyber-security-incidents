# [사고 기록] UFP Technologies (미국)

> 한 줄 요약: 청구·출하 라벨 IT 시스템 데이터 탈취·파괴. 사이버 공격, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0224-UFP-TECHNOLOGIES |
| 대상 | UFP Technologies (미국) |
| 구분 | 해외 |
| 발생일 | 2.14 |
| 공개일 | 2.24 |
| 유형 | 데이터 탈취·파괴 |
| 피해 | 청구·출하 라벨 IT 시스템 데이터 탈취·파괴 |
| 원인 | 사이버 공격, 침투 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일회용 의료기기 제조사 UFP Technologies가 IT 시스템 침해로 일부 데이터가 탈취·파괴됐다고 SEC에 공시했습니다 [공식]. 청구·출하 라벨 시스템이 영향을 받았지만 대체 절차와 백업으로 운영은 이어졌다고 했습니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 2월 14일 IT 시스템의 수상한 활동을 탐지해 영향 시스템을 격리했고, 공격자는 제거됐다고 밝혔습니다. [공식] ([BankInfoSecurity, Medical Device Maker Reports Data Theft Hack to SEC (2026.2)](https://www.bankinfosecurity.com/medical-device-maker-reports-data-theft-hack-to-sec-a-30847))
- 일부 데이터가 탈취되거나 파괴됐고, 영향받은 곳은 고객 출하용 청구·라벨 발행 시스템이라고 했습니다. [공식] ([BankInfoSecurity, Medical Device Maker Reports Data Theft Hack to SEC (2026.2)](https://www.bankinfosecurity.com/medical-device-maker-reports-data-theft-hack-to-sec-a-30847))
- 비상 계획과 백업으로 운영은 계속됐고 재무 영향은 크지 않으며 대응 비용 상당 부분은 보험으로 보전된다고 했습니다. 랜섬웨어 여부는 답하지 않았습니다. [공식] ([BankInfoSecurity, Medical Device Maker Reports Data Theft Hack to SEC (2026.2)](https://www.bankinfosecurity.com/medical-device-maker-reports-data-theft-hack-to-sec-a-30847))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 제조사 IT의 원격 접속·외부 노출 지점과 관리자 계정부터 점검합니다.
- **출하 연속성:** 청구·라벨 시스템처럼 출하를 막는 시스템은 오프라인 백업과 수기 대체 절차를 미리 시험합니다.

## 참고 자료

- BankInfoSecurity, Medical Device Maker Reports Data Theft Hack to SEC (2026.2): https://www.bankinfosecurity.com/medical-device-maker-reports-data-theft-hack-to-sec-a-30847
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
