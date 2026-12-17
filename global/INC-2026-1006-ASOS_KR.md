# [사고 기록] ASOS (영국)

> 한 줄 요약: 고객 이름·연락처 접근, 앱 가짜 푸시 발송. 사칭으로 직원 로그인 정보를 받아내 외부 플랫폼 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1006-ASOS |
| 대상 | ASOS (영국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 10.6 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름·연락처 접근, 앱 가짜 푸시 발송 |
| 원인 | 신뢰 연락처 사칭으로 직원 계정 탈취 → 외부 플랫폼 접근 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 10월 6일 일부 고객 앱에 ASOS 이름으로 "회사가 해킹됐다"는 무단 푸시 알림이 갔고, ASOS는 같은 날 조사 사실을 공개했습니다 [공식].
- 이름·연락처 등 기본 개인정보에 접근됐고 카드 정보·계정 비밀번호는 영향이 없다고 밝혔습니다 [공식]. 영국 NCSC는 알림을 못 받은 고객도 영향권으로 보라고 권고했습니다 [공식].
- 피해 고객 수는 공개하지 않았습니다.

## 2. 공격 기법

- 공격자는 신뢰하는 연락처를 사칭해 직원 계정 로그인 정보를 받아냈습니다. [공식] ([ASOS, Latest ASOS Security Incident Update (2026.10)](https://www.asos.com/customer-care/engagement/unauthorised-asos-notification/))
- 이 계정으로 ASOS가 쓰는 외부 플랫폼의 정보에 접근했고, 같은 접근으로 고객에게 푸시 알림을 보냈습니다. [공식] ([ASOS, Latest ASOS Security Incident Update (2026.10)](https://www.asos.com/customer-care/engagement/unauthorised-asos-notification/))
- 알림에는 Snowflake 인스턴스를 장악했다는 주장이 담겼지만 Snowflake는 자사 플랫폼 침해를 찾지 못했다고 밝혔습니다. [보도] ([Infosecurity Magazine, ASOS Confirms Data Breach Linked to Stolen Employee Credentials (2026.10)](https://www.infosecurity-magazine.com/news/asos-data-breach-stolen-employee/))
- ASOS는 고객 소통용 외부 플랫폼 접근을 막았고, 전문가들은 알림을 협박 시도로 봤습니다. [보도] ([Intelligent CISO, ASOS confirms cyber-incident as customer information may have been accessed (2026.10.6)](https://www.intelligentciso.com/2026/10/06/asos-customers-urged-to-remain-vigilant-amid-apparent-cyber-incident/))

## 3. 재발 방지 점검 포인트

- **직원 계정:** 사칭 연락으로 로그인 정보를 넘기지 않게 피싱 방지형 MFA와 본인 확인 절차를 둡니다.
- **외부 마케팅·푸시 플랫폼:** 발송 권한 계정을 최소화하고 전체 고객 대상 발송에 승인 단계를 둡니다.
- **이상 발송 탐지:** 평소와 다른 문구·시간대의 대량 푸시를 실시간으로 잡아 멈춥니다.

## 참고 자료

- ASOS, Latest ASOS Security Incident Update (2026.10): https://www.asos.com/customer-care/engagement/unauthorised-asos-notification/
- NCSC, Incident affecting ASOS customers (2026.10.6): https://www.ncsc.gov.uk/news/incident-affecting-asos-customers
- Intelligent CISO, ASOS confirms cyber-incident as customer information may have been accessed (2026.10.6): https://www.intelligentciso.com/2026/10/06/asos-customers-urged-to-remain-vigilant-amid-apparent-cyber-incident/
- Infosecurity Magazine, ASOS Confirms Data Breach Linked to Stolen Employee Credentials (2026.10): https://www.infosecurity-magazine.com/news/asos-data-breach-stolen-employee/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
