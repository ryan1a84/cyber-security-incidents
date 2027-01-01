# [사고 기록] MetLife (보험, 미국)

> 한 줄 요약: 미국 단체보험 포털 데이터 노출(항목·인원 미공개). 미국 단체보험 포털 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-METLIFE |
| 대상 | MetLife (보험, 미국) |
| 구분 | 해외 |
| 발생일 | 11.18 탐지 |
| 공개일 | 12.15 |
| 유형 | 정보 유출 |
| 피해 | 미국 단체보험 포털 데이터 노출(항목·인원 미공개) |
| 원인 | 미국 단체보험 포털 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- MetLife가 11월 18일 침해를 탐지했고 12월 15일 미국 증권거래위원회 공시로 공개했습니다. 미국 단체보험 포털의 데이터가 노출됐습니다. [보도]
- 일부 시스템을 하루가 안 되게 차단했다가 포털을 복구했습니다. 노출된 정보의 종류와 인원은 밝히지 않았습니다. [보도]

## 2. 공격 기법

- 이 포털은 가입자가 의료·치과 보험 혜택과 개인정보, 결제정보를 관리하는 곳입니다. 다른 시스템의 운영에는 차질이 없었다고 회사가 밝혔습니다. [보도] ([SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12)](https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12)](https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/))
- 찾아본 곳: SecurityWeek, TechCrunch.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원인이 공개되면 같은 조건의 포털이 있는지 바로 대조할 수 있게 외부 공개 포털 목록을 최신으로 유지합니다.
- **단체보험 포털 조회 통제:** 가입자 정보를 대량으로 조회하는 세션을 탐지하고 자동으로 끊는 한도를 둡니다.

## 참고 자료

- SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12.16): https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/
- TechCrunch, MetLife confirms data breach after November cyberattack (2026.12.15): https://techcrunch.com/2026/12/15/metlife-confirms-data-breach-after-november-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
