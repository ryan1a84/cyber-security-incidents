# [사고 기록] 맥케슨 (의약품 유통·헬스케어 IT, 미국)

> 한 줄 요약: 외부 SaaS 데이터 반출 확인, 범위 조사 중. 외부 애플리케이션 무단 접근(보이스피싱 주장).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0828-MCKESSON |
| 대상 | 맥케슨 (의약품 유통·헬스케어 IT, 미국) |
| 구분 | 해외 |
| 발생일 | 8.21~8.25 |
| 공개일 | 8.28 |
| 유형 | 정보 유출 |
| 피해 | 외부 SaaS 데이터 반출 확인, 범위 조사 중 |
| 원인 | 외부 애플리케이션 무단 접근(보이스피싱 주장) |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 맥케슨이 8-K로 외부(제3자) 애플리케이션 무단 접근과 데이터 반출을 공시했습니다 [공식]. ShinyHunters는 환자 관련 2억 8,400만 행을 빼냈다고 주장하지만 검증되지 않았습니다 [주장]. 규모 미공개라 피해 규모는 '작음'으로 둡니다.

## 2. 공격 기법

- 맥케슨은 8월 25일 사고를 발견했고, 제3자 애플리케이션 무단 접근과 데이터 반출을 확인했으며 범위는 조사 중이라고 밝혔습니다. [공식] ([BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08)](https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/))
- ShinyHunters는 직원 여러 명을 보이스피싱으로 속여 Okta SSO 계정을 얻은 뒤 Salesforce·Snowflake에 들어가 8월 21~25일 약 1TB를 빼냈다고 주장합니다. [주장] ([BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08)](https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/))
- 'mckesson[.]claims' 유사 도메인이 쓰였다는 제보가 있고, 이는 ReliaQuest가 정리한 ShinyHunters 캠페인과 맞습니다. [보도] ([BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08)](https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/))
- 그룹은 5,523만 달러를 요구했다고 주장합니다. [주장] ([BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08)](https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/))

## 3. 재발 방지 점검 포인트

- **SSO 계정:** 전화 사칭에 의한 MFA 승인·재등록을 막도록 피싱 저항형 MFA와 헬프데스크 본인 확인 절차를 둡니다. (추정 경로 기준)
- **SaaS 반출 탐지:** Salesforce·Snowflake 대량 조회·내보내기와 새 OAuth 앱 연결을 실시간 경보로 묶습니다.
- **유사 도메인:** 회사명 유사 도메인 등록을 감시해 피싱 페이지를 빨리 차단합니다.

## 참고 자료

- BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08.28): https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
