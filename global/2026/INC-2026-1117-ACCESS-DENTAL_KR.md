# [사고 기록] Access Dental Management (치과 경영지원, 미국)

> 한 줄 요약: 텍사스 34만여 명, 주민번호·의료·보험 정보. WorldLeaks 데이터 탈취 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1117-ACCESS-DENTAL |
| 대상 | Access Dental Management (치과 경영지원, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 (2026.6 공격 주장) |
| 공개일 | 11.17 |
| 유형 | 랜섬웨어 |
| 피해 | 텍사스 34만여 명, 주민번호·의료·보험 정보 |
| 원인 | WorldLeaks 데이터 탈취 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 텍사스 치과 경영지원 업체 Access Dental Management가 주 법무장관에 341,039명 피해를 신고하고 통지문을 보냈습니다 [공식].
- 데이터 탈취·협박 그룹 WorldLeaks가 6월 공격과 환자 정보 탈취를 주장했습니다 [주장].

## 2. 공격 기법

- 유출 항목은 이름, 주소, 생년월일, 주민번호, 진료 기록, 건강보험 정보입니다. [공식] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))
- WorldLeaks는 몸값을 내지 않으면 데이터를 공개하겠다고 했습니다. [주장] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: HIPAA Journal, Cyber Management Alliance 11월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 여러 치과 진료 데이터를 모으는 경영지원 시스템의 외부 접속 경로부터 점검합니다.
- **반출 탐지:** 대용량 외부 전송을 경보로 올려 협박형 탈취를 일찍 잡습니다.

## 참고 자료

- HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11.20): https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
