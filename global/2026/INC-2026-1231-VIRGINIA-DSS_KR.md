# [사고 기록] 버지니아주 사회복지부 (CommonHelp·식료품 지원 EBT, 미국)

> 한 줄 요약: 식료품 지원 카드(EBT) 정보와 일부 주민 개인정보 접근, 인원 미공개. 사회복지 시스템 여러 대 사이버 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1231-VIRGINIA-DSS |
| 대상 | 버지니아주 사회복지부 (CommonHelp·식료품 지원 EBT, 미국) |
| 구분 | 해외 |
| 발생일 | 12.24~12.25 |
| 공개일 | 12.31 |
| 유형 | 무단 접근 |
| 피해 | 식료품 지원 카드(EBT) 정보와 일부 주민 개인정보 접근, 인원 미공개 |
| 원인 | 사회복지 시스템 여러 대 사이버 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.24~12.25: 복지 신청 사이트 CommonHelp와 사례관리 시스템이 공격받았습니다. [보도]
- 12.31: 주지사가 비상사태를 선포했습니다. 대응 예산은 최대 1,200만 달러입니다. [보도]
- 1월 현금 지원(TANF)은 하루 늦어집니다. CommonHelp는 복구됐고 일부 서비스는 멈춰 있습니다. [보도]
- 12.15 공개된 4개 기관 공격(INC-2026-1215-VIRGINIA-STATE-AGENCIES)과는 다른 공격입니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([DysruptionHub, Virginia declares cyber emergency (2026.12.31)](https://dysruptionhub.com/virginia-cyber-state-of-emergency-social-services/))
- 찾아본 곳: DysruptionHub, WSET, CBS19.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 복지 시스템의 카드 정보 조회 기록과 관리자 접속을 먼저 확인합니다.
- **지급 연속성:** 전산이 멈춰도 지원금을 줄 수동 절차와 기한을 정해 둡니다.

## 참고 자료

- DysruptionHub, Virginia declares cyber emergency (2026.12.31): https://dysruptionhub.com/virginia-cyber-state-of-emergency-social-services/
- WSET, VDSS says cyberattack hit multiple systems (2026.12.31): https://wset.com/news/local/vdss-says-cyberattack-hit-multiple-state-systems-tanf-benefits-delayed

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
