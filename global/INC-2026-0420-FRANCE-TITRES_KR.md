# [사고 기록] France Titres (ANTS, 프랑스)

> 한 줄 요약: 신분증·운전면허 발급기관 포털 1,170만 계정 정보 유출. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0420-FRANCE-TITRES |
| 대상 | France Titres (ANTS, 프랑스) |
| 구분 | 해외 |
| 발생일 | 4.15 |
| 공개일 | 4.20 |
| 유형 | 정보 유출 |
| 피해 | ants.gouv.fr 1,170만 계정 정보 유출 |
| 원인 | 포털 계정 데이터 유출, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 신분증·여권·차량등록 발급을 맡는 프랑스 정부기관 France Titres(ANTS)가 포털 계정 정보 유출을 확인했습니다 [공식]. 해커가 1,900만 건을 판다고 주장한 뒤 기관이 1,170만 계정 피해를 확인했습니다 [공식·주장].

## 2. 공격 기법

- 4월 15일 ants.gouv.fr 계정 보유자 데이터가 노출될 수 있는 보안 사고를 탐지했습니다. [공식] ([BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21)](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/))
- 로그인 ID·이름·이메일·생년월일·고유 계정번호, 일부는 주소·출생지·전화번호가 포함됩니다. [공식] ([BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21)](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/))
- 4월 16일 'breach3d'가 해킹 포럼에 최대 1,900만 건을 판다고 올렸습니다. [주장] ([BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21)](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/))
- 이후 1,170만 계정이 영향을 받았다고 확인하고 CNIL·파리 검찰에 신고했으며 ANSSI가 조사에 참여했습니다. [공식] ([BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21)](https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/))
- 침투 방법·취약점 종류는 미공개
- 찾아본 곳: BleepingComputer, Check Point 주간 보고서

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 시민 포털의 계정 조회 API와 관리자 접근 경로부터 점검합니다.
- **2차 피해:** 유출 정보로 기관을 사칭하는 문자·전화를 미리 경고합니다.

## 참고 자료

- BleepingComputer, French govt agency confirms breach as hacker offers to sell data (2026.4.21): https://www.bleepingcomputer.com/news/security/french-govt-agency-confirms-breach-as-hacker-offers-to-sell-data/
- Check Point Research, 27th April – Threat Intelligence Report (2026.4.27): https://research.checkpoint.com/2026/27th-april-threat-intelligence-report/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
