# [사고 기록] Serrala (청구·결제 SW, 독일) 경유 네덜란드 보험사

> 한 줄 요약: Menzis 약 11.5만·Achmea 계열 약 19.8만 명 납부 정보. 보험료 청구 SW 업체 시스템 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-SERRALA |
| 대상 | Serrala (청구·결제 SW, 독일) 경유 네덜란드 보험사 |
| 구분 | 해외 |
| 발생일 | 12.23 |
| 공개일 | 12.23 |
| 유형 | 공급망 |
| 피해 | Menzis 약 11.5만·Achmea 계열 약 19.8만 명 납부 정보 |
| 원인 | 보험료 청구 SW 업체 시스템 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 12.23 결제 처리 업체 Serrala 시스템에 외부인이 접근해, 네덜란드 보험사들의 고객 납부 정보가 열람됐을 수 있습니다. [보도]
- 건강보험사 Menzis 약 11만 5천 명, Achmea 계열(Zilveren Kruis·Centraal Beheer·Interpolis·De Friesland·FBTO) 약 19만 8천 명이며 Dela도 포함됩니다. [보도]

## 2. 공격 기법

- 보험사 시스템이 아니라 납부 요청을 처리하는 소프트웨어 업체를 통해 여러 보험사 자료에 한꺼번에 접근했습니다. [보도] ([BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12)](https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12)](https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0))
- 찾아본 곳: BusinessWise.

## 3. 재발 방지 점검 포인트

- **위탁사 데이터 최소화:** 외부 업체에 넘기는 고객 항목을 업무에 꼭 필요한 것으로 줄이고, 끝난 데이터는 삭제 확인서를 받습니다.
- **SaaS 고객 격리:** 한 고객사나 공용 도구가 뚫려도 다른 고객사 자료로 넘어가지 못하게 테넌트별 키와 저장소를 나눕니다.
- **납부 요청 사칭 주의:** 가짜 납부 요청이 뒤따를 수 있으니 고객이 앱에서 청구 내역을 대조하게 안내합니다.

## 참고 자료

- BusinessWise, Alle grote cyberaanvallen en hacks in Nederland in 2026 (2026.12.25): https://www.businesswise.nl/strategie/overzicht-hacks-cyberaanvallen-nederland-2026~72d1dc0

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
