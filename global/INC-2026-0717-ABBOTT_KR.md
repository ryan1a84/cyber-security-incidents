# [사고 기록] 애보트 (Abbott, 미국)

> 한 줄 요약: 암 진단 사업 구형 시스템의 환자 약 1,450만 명 정보. 직원 대상 보이스피싱으로 SSO 계정 탈취 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0717-ABBOTT |
| 대상 | 애보트 (Abbott, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.17 |
| 유형 | 정보 유출 |
| 피해 | 암 진단 사업 구형 시스템의 환자 약 1,450만 명 정보 |
| 원인 | 직원 대상 보이스피싱으로 SSO 계정 탈취 주장 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 애보트가 암 진단 사업부(옛 Exact Sciences 시스템)의 일부 내부 시스템에 무단 접근이 있었다고 확인했습니다 [공식].
- ShinyHunters는 6월 중순 직원 여러 명에게 보이스피싱을 걸어 Microsoft Entra SSO 계정을 탈취했고, 고객 정보 3천만 행·SSN 100만 건 이상을 빼냈다고 주장했습니다 [주장].
- 별건으로 ShadowByt3$가 외부 호스팅 고객 포털 LabCentral을 털었다고 주장했지만, 애보트는 공개 참고 문서만 있는 곳이라고 반박했습니다 [공식].
- 후속(12.22): 12월 환자 통지를 시작했고 피해 인원은 약 1,450만 명으로 집계됐습니다. 옛 Exact Sciences 암 진단 사업의 구형 시스템이 대상입니다 [보도].

## 2. 공격 기법

- 암 진단 사업부의 제한된 내부 시스템에 무단 접근이 있었고, 다른 사업부로는 번지지 않았다고 밝혔습니다. [공식] ([BleepingComputer, Abbott Laboratories probes two cyber incidents amid extortion claims (2026.07)](https://www.bleepingcomputer.com/news/security/abbott-laboratories-probes-two-cyber-incidents-amid-extortion-claims/))
- ShinyHunters는 6월 중순 직원 대상 보이스피싱으로 Entra SSO 계정을 탈취해 ServiceNow·SharePoint·Databricks·Coupa 데이터를 가져갔다고 주장했습니다. [주장] ([BleepingComputer, Abbott Laboratories probes two cyber incidents amid extortion claims (2026.07)](https://www.bleepingcomputer.com/news/security/abbott-laboratories-probes-two-cyber-incidents-amid-extortion-claims/))
- ShadowByt3$는 7월 4일 탈취한 고객 자격증명으로 LabCentral 포털에 들어가 API로 파일을 천천히 빼냈다고 주장했습니다. [주장] ([BleepingComputer, Abbott Laboratories probes two cyber incidents amid extortion claims (2026.07)](https://www.bleepingcomputer.com/news/security/abbott-laboratories-probes-two-cyber-incidents-amid-extortion-claims/))
- Security Boulevard는 두 조직의 이중 협박 사고로 정리했습니다. [보도] ([Security Boulevard, The July 2026 data breach roundup (2026.08)](https://securityboulevard.com/2026/08/from-perimeter-disruption-to-double-extortion-the-july-2026-data-breach-roundup/))

## 3. 재발 방지 점검 포인트

- **SSO 계정:** 헬프데스크·전화로 MFA 재등록이나 비밀번호 초기화를 해 줄 때 본인 확인 절차를 강화합니다 (추정 경로 기준).
- **SaaS 연쇄:** SSO 하나로 열리는 SaaS 앱의 대량 조회·내보내기를 묶어서 탐지합니다 (추정 경로 기준).

## 참고 자료

- BleepingComputer, 애보트 사이버 사고 2건 조사 (2026.7.17): https://www.bleepingcomputer.com/news/security/abbott-laboratories-probes-two-cyber-incidents-amid-extortion-claims/
- Security Boulevard, July 2026 data breach roundup (2026.8): https://securityboulevard.com/2026/08/from-perimeter-disruption-to-double-extortion-the-july-2026-data-breach-roundup/
- HIPAA Journal, Abbott Notifies 14.5 Million Individuals About July 2026 Data Breach (2026.12.22): https://www.hipaajournal.com/abbott-investigating-cyberattack-claims/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
