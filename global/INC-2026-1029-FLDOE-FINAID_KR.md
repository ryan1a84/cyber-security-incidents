# [사고 기록] 플로리다주 교육부(학자금 포털) (미국)

> 한 줄 요약: 최대 약 490만 명(SSN 포함). 학자금 지원 포털 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1029-FLDOE-FINAID |
| 대상 | 플로리다주 교육부(학자금 포털) (미국) |
| 구분 | 해외 |
| 발생일 | 10월 초 (10.19 인지) |
| 공개일 | 10.29 |
| 유형 | 정보 유출 |
| 피해 | 최대 약 490만 명(SSN 포함) |
| 원인 | 학자금 지원 포털 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 플로리다주 교육부(FLDOE)가 학자금 지원 웹사이트에 대한 범죄적 무단 접근을 확인했습니다 [공식].
- 약 490만 명이 영향을 받을 수 있고, 유출 항목에 SSN·생년월일·주소가 있습니다 [공식]. 장학금·지급 업무는 영향이 없다고 했습니다.

## 2. 공격 기법

- 해커는 10월 초 학자금 지원 웹사이트에 접근했고, 교육부는 10월 19일 이를 알았습니다. [보도] ([CBS Miami, Hackers breached Florida's Department of Education financial aid website, officials confirm (2026.10)](https://www.cbsnews.com/miami/news/florida-department-of-education-financial-aid-website-data-breach-october-2026/))
- 교육부는 영향 인원을 약 490만 명으로 밝혔고, 사람마다 유출 항목이 다를 수 있다고 했습니다. [공식] ([SecurityWeek, Florida Student Aid Website Hack Puts Data of 4.9 Million People at Risk (2026.11)](https://www.securityweek.com/florida-student-aid-website-hack-puts-data-of-4-9-million-people-at-risk/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: SecurityWeek, CBS Miami, 보안 매체 검색. [보도] ([SecurityWeek, Florida Student Aid Website Hack Puts Data of 4.9 Million People at Risk (2026.11)](https://www.securityweek.com/florida-student-aid-website-hack-puts-data-of-4-9-million-people-at-risk/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 학자금 포털의 외부 노출 페이지·API와 관리자 계정부터 점검합니다.
- **보관 정보:** 오래된 신청자 SSN은 보관 기한을 정해 지우거나 분리 보관합니다.

## 참고 자료

- CBS Miami, Hackers breached Florida's Department of Education financial aid website, officials confirm (2026.10.29): https://www.cbsnews.com/miami/news/florida-department-of-education-financial-aid-website-data-breach-october-2026/
- SecurityWeek, Florida Student Aid Website Hack Puts Data of 4.9 Million People at Risk (2026.11.2): https://www.securityweek.com/florida-student-aid-website-hack-puts-data-of-4-9-million-people-at-risk/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
