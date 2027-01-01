# [사고 기록] Monash IVF (난임 치료, 호주)

> 한 줄 요약: 난임 치료·건강 정보, 일부 신분증·Medicare·계좌. 웹사이트 취약점 악용과 사회공학 병행.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1204-MONASH-IVF |
| 대상 | Monash IVF (난임 치료, 호주) |
| 구분 | 해외 |
| 발생일 | 12.1~12.2 확인 |
| 공개일 | 12.4 |
| 유형 | 정보 유출 |
| 피해 | 난임 치료·건강 정보, 일부 신분증·Medicare·계좌 |
| 원인 | 웹사이트 취약점 악용과 사회공학 병행 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 호주 난임 치료 기업 Monash IVF가 12월 4일 ASX 공시로 환자 건강·치료 정보 탈취를 알렸습니다 [공식].
- 진료와 배아·난자·정자 보관에는 영향이 없었고, 피해 인원은 집계 중입니다 [공식].

## 2. 공격 기법

- 12월 1~2일 사고를 확인했고 12월 4일 ASX 공시로 알렸습니다. [공식] ([BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12)](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/))
- 공격자는 웹사이트 취약점을 악용하고 사회공학 기법을 함께 써 시스템에 접근했습니다. 취약점과 사회공학 수법의 구체적 내용은 미공개입니다. [공식] ([BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12)](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/))
- 건강·치료 정보를 복사해 갔고, 일부는 이름·연락처·생년월일·정부 신분증·Medicare 번호·은행 계좌·금융 정보까지 포함됐습니다. [공식] ([BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12)](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/))
- OAIC·ACSC에 신고했고, 범행을 주장한 랜섬웨어 조직은 아직 없습니다. [보도] ([BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12)](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/))

## 3. 재발 방지 점검 포인트

- **웹사이트 취약점:** 환자용 웹사이트 구성요소의 패치 상태를 점검하고 외부 취약점 진단을 정기적으로 받습니다.
- **사회공학:** 헬프데스크·직원 대상 사칭 요청에 본인 확인 절차를 강화합니다.
- **진료 정보:** 치료 기록과 신분증·Medicare 번호를 분리 저장하고 대량 조회를 탐지합니다.

## 참고 자료

- BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12.6): https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
