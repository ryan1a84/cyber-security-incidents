# [사고 기록] MCBS (의료 청구 위탁사, 미국)

> 한 줄 요약: 의료 청구·수익관리 위탁사 침해로 고객 의료기관 환자 126만 명 SSN·진료 정보 유출. PEAR가 탈취 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0701-MCBS |
| 대상 | MCBS (의료 청구 위탁사, 미국) |
| 구분 | 해외 |
| 발생일 | 2025.9.22 |
| 공개일 | 7.1 |
| 유형 | 정보 유출 |
| 피해 | 환자 126만 명 SSN·진료 정보 유출 |
| 원인 | 네트워크 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 조지아주 오거스타의 의료 청구·수익관리(RCM) 위탁사 MCBS가 고객 의료기관 환자 1,261,464명의 정보 유출을 알렸습니다 [공식].
- 한 위탁사를 거쳐 여러 의료기관 환자가 피해를 본 연쇄 사고입니다.
- 공개일 7.1은 CM-Alliance 7월 정리의 첫 보도일 기준입니다. 회사 통지문 날짜는 확인하지 못했습니다.

## 2. 공격 기법

- 2025년 9월 22~25일 무단 접근이 있었고 9월 25일께 탐지했습니다. 데이터 검토는 2026년 5월 28일 끝났습니다. [공식] ([HIPAA Journal, MCBS Cyberattack Data Breach (2026.07)](https://www.hipaajournal.com/mcbs-cyberattack-data-breach/))
- 유출 항목은 이름·주소·생년월일·사회보장번호·병력·진단·치료 정보·건강보험 번호입니다. [공식] ([HIPAA Journal, MCBS Cyberattack Data Breach (2026.07)](https://www.hipaajournal.com/mcbs-cyberattack-data-breach/))
- 암호화 없이 탈취·협박만 하는 PEAR가 3TB를 빼냈다고 주장하고, 몸값을 못 받자 데이터를 공개했습니다. [주장] ([HIPAA Journal, MCBS Cyberattack Data Breach (2026.07)](https://www.hipaajournal.com/mcbs-cyberattack-data-breach/))
- 찾아본 곳: HIPAA Journal, CM-Alliance 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 위탁사가 받아 가는 환자 데이터 범위를 청구에 필요한 항목으로 줄이고 보관 기한을 계약에 넣습니다.
- **대량 반출:** 3TB 규모 반출이 나가기 전에 잡도록 외부 전송량 이상 탐지를 둡니다.

## 참고 자료

- HIPAA Journal, MCBS cyberattack data breach (2026.7.27): https://www.hipaajournal.com/mcbs-cyberattack-data-breach/
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
