# [사고 기록] 시스테미 인포르마티비 (IBM 이탈리아 자회사, 이탈리아)

> 한 줄 요약: 공공·민간 IT 운영사 침해, 웹사이트 수 시간 중단. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0503-IBM-SISTEMI-INFORMATIVI |
| 대상 | 시스테미 인포르마티비 (IBM 이탈리아 자회사, 이탈리아) |
| 구분 | 해외 |
| 발생일 | 4월 말 |
| 공개일 | 5.3 |
| 유형 | 서비스 중단 |
| 피해 | 웹사이트 수 시간 중단, 피해 범위 미공개 |
| 원인 | 침투 경로 미공개, 국가 배후 의혹 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 이탈리아 공공기관·기업의 IT 시스템을 운영하는 IBM 이탈리아 자회사가 4월 말 침해를 당했고, 5월 3일 현지 일간지 보도로 알려졌습니다 [보도]. IBM은 사고를 확인하고 차단했다고 밝혔습니다 [공식].

## 2. 공격 기법

- 4월 말 침해로 회사 웹사이트가 몇 시간 동안 접속되지 않았습니다. [보도] ([Security Affairs, Salt Typhoon breach IBM subsidiary in Italy (2026.05.03)](https://securityaffairs.com/191638/apt/salt-typhoon-breach-ibm-subsidiary-in-italy-a-warning-for-europes-digital-defenses.html))
- IBM은 사고를 확인해 차단했고 시스템이 안정됐다고 했지만 범위는 밝히지 않았습니다. [공식] ([Security Affairs, Salt Typhoon breach IBM subsidiary in Italy (2026.05.03)](https://securityaffairs.com/191638/apt/salt-typhoon-breach-ibm-subsidiary-in-italy-a-warning-for-europes-digital-defenses.html))
- 현지 정보 소식통은 중국 연계 Salt Typhoon을 지목했지만, 이후 갱신에서 귀속이 틀렸을 수 있다고 정정했습니다. [보도] ([Security Affairs, Salt Typhoon breach IBM subsidiary in Italy (2026.05.03)](https://securityaffairs.com/191638/apt/salt-typhoon-breach-ibm-subsidiary-in-italy-a-warning-for-europes-digital-defenses.html))
- 공공기관 시스템·데이터 침해는 확인되지 않았다고 보도됐습니다. [보도] ([Security Affairs, Salt Typhoon breach IBM subsidiary in Italy (2026.05.03)](https://securityaffairs.com/191638/apt/salt-typhoon-breach-ibm-subsidiary-in-italy-a-warning-for-europes-digital-defenses.html))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Security Affairs(라 레푸블리카 인용), CERT-EU 5월 브리프.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객사 시스템에 닿는 운영사 관리 계정과 원격 접속 장비부터 점검합니다.
- **위탁 운영사:** 운영사 침해 시 고객사 통보 기준과 접속 차단 절차를 계약에 넣어 둡니다.

## 참고 자료

- Security Affairs, Salt Typhoon breach IBM subsidiary in Italy (2026.05.03): https://securityaffairs.com/191638/apt/salt-typhoon-breach-ibm-subsidiary-in-italy-a-warning-for-europes-digital-defenses.html
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
