# [사고 기록] 언리미티드 테크놀로지 시스템즈 (UTS, 미국)

> 한 줄 요약: 병원 수익관리 소프트웨어 업체 침해로 380만 명 SSN·신분증 사본·진단 정보 유출. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0723-UNLIMITED-TECHNOLOGY-SYSTEMS |
| 대상 | 언리미티드 테크놀로지 시스템즈 (UTS, 미국) |
| 구분 | 해외 |
| 발생일 | 2025.10.5 |
| 공개일 | 7.23 |
| 유형 | 정보 유출 |
| 피해 | 380만 명 SSN·신분증 사본·진단 정보 유출 |
| 원인 | 상용 데이터센터 내 무단 활동, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 오하이오주 신시내티의 수익관리·진료관리 소프트웨어 업체 UTS가 2025년 10월 침해를 2026년 7월 확인해 알렸습니다 [공식].
- 미 보건부(HHS OCR) 신고 기준 피해는 3,803,750명입니다. 여러 의료기관 환자가 한 업체를 거쳐 피해를 봤습니다.
- 공개일 7.23은 HIPAA Journal 첫 보도 기준입니다. 회사 통지는 이보다 이를 수 있습니다.

## 2. 공격 기법

- 회사는 "상용 데이터센터 안에서 무단 활동"을 2025년 10월 19일 확인했다고 통지했습니다. [공식] ([HIPAA Journal, Patient Data Exposed at Ohio Revenue Cycle Management Company (2026.08)](https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/))
- 공격자는 2025년 10월 5~10일 네트워크에 접근했고 이 기간에 파일을 복사했을 수 있습니다. [공식] ([HIPAA Journal, Patient Data Exposed at Ohio Revenue Cycle Management Company (2026.08)](https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/))
- 유출 항목은 이름·주소·연락처·생년월일·건강보험·사회보장번호·진단 정보와 신분증 스캔본입니다. 전체 진료기록·의료영상은 빠졌습니다. [공식] ([HIPAA Journal, Patient Data Exposed at Ohio Revenue Cycle Management Company (2026.08)](https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/))
- 책임을 주장한 공격 그룹은 없습니다. [보도] ([HIPAA Journal, Patient Data Exposed at Ohio Revenue Cycle Management Company (2026.08)](https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/))
- 찾아본 곳: HIPAA Journal, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 상용 데이터센터에 둔 서버의 원격 관리 경로와 관리자 계정을 점검합니다.
- **신분증 사본:** 업무에 필요 없는 신분증 스캔본은 보관하지 않거나 별도 암호화 저장소로 옮깁니다.

## 참고 자료

- HIPAA Journal, Patient data exposed at Ohio revenue cycle management company (2026.8.6 갱신): https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
