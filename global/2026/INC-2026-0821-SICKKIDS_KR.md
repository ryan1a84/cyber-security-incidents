# [사고 기록] 토론토 아동병원 SickKids (캐나다)

> 한 줄 요약: 외부 소프트웨어 취약점으로 직원·채용 지원자 정보 노출. 진료 시스템·환자 정보는 무관.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0821-SICKKIDS |
| 대상 | 토론토 아동병원 SickKids (캐나다) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 8.21 |
| 유형 | 정보 유출 |
| 피해 | 전·현직 직원·지원자 개인정보 노출 가능성 |
| 원인 | 외부 소프트웨어 취약점, 제품 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 토론토 아동병원(SickKids)은 직원·채용 지원자 개인정보가 노출됐을 수 있다고 8월 셋째 주 공지했습니다 [공식].
- 대상은 SickKids, 소아 클리닉 Boomerang, SickKids 재단의 전·현직 직원과 지원자이며, 24개월 신용 모니터링을 제공합니다 [공식].

## 2. 공격 기법

- 다른 기관도 쓰는 외부 소프트웨어의 취약점이 원인이라고 했지만 제품·CVE는 밝히지 않았습니다. [공식] ([BleepingComputer, SickKids 직원·지원자 정보 노출 (2026.8)](https://www.bleepingcomputer.com/news/security/sickkids-data-breach-exposes-employee-and-job-applicant-info/))
- 외부 채용 사이트를 잠시 내렸다가 복구했습니다. [공식] ([BleepingComputer, SickKids 직원·지원자 정보 노출 (2026.8)](https://www.bleepingcomputer.com/news/security/sickkids-data-breach-exposes-employee-and-job-applicant-info/))
- 진료 시스템과 환자 정보는 영향이 없다고 했습니다. [공식] ([BleepingComputer, SickKids 직원·지원자 정보 노출 (2026.8)](https://www.bleepingcomputer.com/news/security/sickkids-data-breach-exposes-employee-and-job-applicant-info/))

## 3. 재발 방지 점검 포인트

- **채용 시스템:** 지원자 정보를 받는 외부 채용·인사 SW는 보안 공지를 구독하고 패치를 바로 적용합니다. (추정 경로 기준)
- **피해 줄이기:** 채용 사이트와 인사 DB를 분리하고, 지난 지원자 정보는 보관 기한 뒤 지웁니다.

## 참고 자료

- BleepingComputer, SickKids data breach exposes employee and job applicant info (2026.8.21): https://www.bleepingcomputer.com/news/security/sickkids-data-breach-exposes-employee-and-job-applicant-info/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
