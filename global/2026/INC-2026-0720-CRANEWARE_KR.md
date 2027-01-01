# [사고 기록] 크레인웨어 (Craneware, 영국)

> 한 줄 요약: 미국 병원 2천여 곳에 원가·청구 소프트웨어를 공급하는 업체의 내부 자료 유출. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0720-CRANEWARE |
| 대상 | 크레인웨어 (Craneware, 영국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.20 |
| 유형 | 정보 유출 |
| 피해 | 임직원·고객사 자료 유출, 미국 병원 2천여 곳 고객 |
| 원인 | 내부 데이터 환경 침입, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 병원 2천여 곳에 병원 재무·청구 소프트웨어를 공급하는 영국 크레인웨어가 런던 AIM 공시로 침해를 알렸습니다 [공식].
- 내부 데이터 환경 일부에서 파일 이름이 대량으로 열람·복사됐고, 임직원 자료와 고객·파트너 기록 일부가 포함됐습니다. 환자 정보 포함 여부는 밝히지 않았습니다.
- Comparitech는 Chaos 조직이 960GB 탈취를 주장했다고 정리했습니다 [주장]. 병원 서비스는 멈추지 않았습니다.

## 2. 공격 기법

- 내부 데이터 환경의 일부(subset)에 침입자가 접근했고, FBI와 영국 ICO에 신고했습니다. [공식] ([The Record, Software provider for US hospitals reports customer data breach (2026.07)](https://therecord.media/software-provider-for-us-hospitals-customer-data-breach))
- 침입은 차단됐고 회사 운영과 병원 서비스는 영향이 없었다고 밝혔습니다. [공식] ([The Record, Software provider for US hospitals reports customer data breach (2026.07)](https://therecord.media/software-provider-for-us-hospitals-customer-data-breach))
- Chaos 조직이 범행과 960GB 탈취를 주장했습니다. [주장] ([Comparitech, Ransomware roundup: July 2026 (2026.08)](https://www.comparitech.com/news/ransomware-roundup-july-2026/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: The Record(공시 인용), Comparitech, WiseGuru 주간 정리. [보도] ([WiseGuru, Weekly Review 2026-07-20 (2026.07)](https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 고객사 데이터가 모이는 내부 파일 저장소의 외부 접근 경로와 관리자 계정부터 점검합니다.
- **공급사 확인:** 병원·기업은 핵심 소프트웨어 공급사가 고객 데이터를 어디에 얼마나 보관하는지 확인해 둡니다.

## 참고 자료

- The Record, 미국 병원 소프트웨어 공급사 Craneware 침해 (2026.7.20): https://therecord.media/software-provider-for-us-hospitals-customer-data-breach
- Comparitech, Ransomware roundup: July 2026 (2026.8.5): https://www.comparitech.com/news/ransomware-roundup-july-2026/
- WiseGuru, Weekly Review 2026-07-20 (2026.7.20): https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
