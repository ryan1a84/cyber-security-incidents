# [사고 기록] Frontline Education (학교 행정 SW, 미국)

> 한 줄 요약: 308만여 명, 주민번호·신분증·건강보험 정보. 제3자 소프트웨어 취약점 악용, 제품명 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1109-FRONTLINE-EDUCATION |
| 대상 | Frontline Education (학교 행정 SW, 미국) |
| 구분 | 해외 |
| 발생일 | 2026.8 (8.14 탐지) |
| 공개일 | 11.9 |
| 유형 | 정보 유출 |
| 피해 | 308만여 명, 주민번호·신분증·건강보험 정보 |
| 원인 | 제3자 소프트웨어 취약점 악용, 제품명 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 K-12 학교 행정 소프트웨어 업체 Frontline Education이 인디애나주 법무장관에 3,085,266명 피해를 신고했습니다 [공식].
- 앞선 다른 주 신고 합계는 약 130만 명이었고, 피해자는 학교 교직원·학생입니다 [보도].

## 2. 공격 기법

- 공격자는 제3자 소프트웨어 제품의 취약점을 악용해 환경 일부에 들어왔습니다. 제품명은 밝히지 않았습니다. [공식] ([SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11)](https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/))
- 8월 14일 탐지해 다음 날 차단했습니다. [공식] ([SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11)](https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/))
- 유출 항목은 주민번호, 생년월일, 운전면허·여권 번호, Medicaid ID 등 건강보험 정보, 학생 ID입니다. [공식] ([SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11)](https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/))
- 공격을 주장한 그룹은 없습니다. [보도] ([SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11)](https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/))

## 3. 재발 방지 점검 포인트

- **외부 노출 제품:** 인터넷에 열린 제3자 제품의 긴급 패치를 자산 목록 기준으로 바로 적용합니다 (추정 경로 기준).
- **학생 데이터:** 주민번호·신분증 번호를 따로 암호화하고 조회 권한을 줄입니다.
- **고객 통지:** 여러 학교 데이터를 맡는 만큼 학교별 영향 범위를 바로 뽑을 수 있게 로그를 둡니다.

## 참고 자료

- SecurityWeek, Over 3 Million People Hit by Frontline Education Data Breach (2026.11.9): https://www.securityweek.com/3-million-people-hit-by-frontline-education-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
