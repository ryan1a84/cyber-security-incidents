# [사고 기록] 플로리다주 도로교통국 DAVID (미국)

> 한 줄 요약: 경찰관 1명의 DAVID 계정으로 운전자·차량 DB가 조회·유출. 기관은 건수 미공개, 공격자는 20만 건 이상 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0908-FLHSMV-DAVID |
| 대상 | 플로리다주 도로교통국 DAVID (미국) |
| 구분 | 해외 |
| 발생일 | 9.3 |
| 공개일 | 9.8 |
| 유형 | 정보 유출 |
| 피해 | 운전자·차량 DB 조회 유출, 규모 미공개(주장 20만 건+) |
| 원인 | 외부 경찰관 계정 정보 탈취해 DB 조회 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- DAVID는 플로리다주 도로교통국(FLHSMV)이 운영하는 운전자·차량 정보 조회 시스템으로, 경찰 등 외부 기관도 씁니다. 9월 8일께 ShinyHunters가 침해를 주장했고, 기관은 9월 4일 침해를 인지했으며 경찰관 계정 정보가 악용됐다고 확인했습니다 [공식].

## 2. 공격 기법

- 공격자(ShinyHunters)는 9월 3일부터 DAVID 레코드 ID를 차례로 넘기며 기록 페이지와 이미지를 내려받았다고 주장했습니다. [주장] ([BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9)](https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/))
- FLHSMV는 플랜트시티 경찰서 직원 1명의 계정 정보가 개인 기기에 부적절하게 보관돼 있다가 악용됐다고 밝혔습니다. [공식] ([BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9)](https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/))
- 공격자는 비밀번호 재설정 결함으로 DMV 직원·FBI 요원 계정까지 썼다고 주장해 기관 설명과 엇갈립니다. [주장] ([BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9)](https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/))
- 기관은 피해 건수를 밝히지 않았고, 공격자는 SSN·면허 정보가 담긴 기록 20만 건 이상을 주장했습니다. [주장] ([Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9)](https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/))
- MFA 적용 여부는 공개되지 않았고, 기관은 침해를 빠르게 막았으며 주 법무장관에 신고했다고 했습니다. [공식] ([BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9)](https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/))

## 3. 재발 방지 점검 포인트

- **외부 기관 계정:** 경찰 등 외부 기관에 준 조회 계정에 MFA와 등록 기기 제한을 겁니다.
- **순차 조회 탐지:** 한 계정이 레코드 ID를 차례로 대량 조회하면 바로 막고 경보를 띄웁니다.
- **비밀번호 재설정:** 공격자가 주장한 재설정 흐름에 본인 확인 우회가 없는지 점검합니다. (추정 경로 기준)

## 참고 자료

- BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9.11): https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/
- Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9.18): https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
