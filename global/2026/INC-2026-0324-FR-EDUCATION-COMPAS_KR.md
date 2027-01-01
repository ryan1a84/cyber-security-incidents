# [사고 기록] 프랑스 교육부 COMPAS (프랑스)

> 한 줄 요약: 교직원 약 24.3만 명 정보 반출. 도용한 외부 계정으로 실습생 관리 시스템 COMPAS에 로그인.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0324-FR-EDUCATION-COMPAS |
| 대상 | 프랑스 교육부 COMPAS (프랑스) |
| 구분 | 해외 |
| 발생일 | 3.15 |
| 공개일 | 3.24 |
| 유형 | 정보 유출 |
| 피해 | 교직원·교육실습생 약 24.3만 명 신원·연락처 |
| 원인 | 외부 계정 도용 후 COMPAS 로그인 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 프랑스 교육부가 3월 24일 교육실습생 관리 시스템 COMPAS에서 약 24만 3천 명 정보가 반출됐다고 발표했습니다 [공식].
- 3월 15일 접근이 있었고 19일 저녁에야 알아챘습니다. ANSSI·CNIL에 신고하고 고소했습니다 [공식].

## 2. 공격 기법

- 교육부는 외부 계정을 도용(usurpation)해 무단 접근했다고 밝혔습니다. [공식] ([프랑스 교육부, Incident de sécurité affectant les données de certains personnels de l'éducation nationale (2026.3)](https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-personnels-de-l-education-nationale-470657))
- 유출 항목은 신원·주소·전화번호, 부재 기간(건강 정보 제외), 지도교사 이름·업무 전화입니다. [공식] ([프랑스 교육부, Incident de sécurité affectant les données de certains personnels de l'éducation nationale (2026.3)](https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-personnels-de-l-education-nationale-470657))
- 유출된 자격증명으로 로그인했고 제로데이 같은 소프트웨어 취약점은 쓰이지 않았으며, 표본이 데이터 판매 사이트에 올라왔다고 보도됐습니다. [보도] ([Journal du Geek, 243 000 enseignants piratés : l'État a mis 4 jours à s'en apercevoir (2026.3)](https://www.journaldugeek.com/2026/03/24/243-000-enseignants-pirates-letat-a-mis-4-jours-a-sen-apercevoir/))

## 3. 재발 방지 점검 포인트

- **외부 계정 로그인:** 외부 기관·위탁 인력 계정에도 MFA를 걸고, 쓰지 않는 계정은 바로 막습니다.
- **대량 반출 탐지:** 한 계정이 수십만 건을 내려받는 행위를 4일이 아니라 당일 잡도록 경보를 둡니다.
- **노출 항목 축소:** 실습생 관리에 필요 없는 주소·부재 기간은 화면·내보내기에서 뺍니다.

## 참고 자료

- 프랑스 교육부, Incident de sécurité affectant les données de certains personnels de l'éducation nationale (2026.3.24): https://www.education.gouv.fr/incident-de-securite-affectant-les-donnees-de-certains-personnels-de-l-education-nationale-470657
- Journal du Geek, 243 000 enseignants piratés : l'État a mis 4 jours à s'en apercevoir (2026.3.24): https://www.journaldugeek.com/2026/03/24/243-000-enseignants-pirates-letat-a-mis-4-jours-a-sen-apercevoir/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
