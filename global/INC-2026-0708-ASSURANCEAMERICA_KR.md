# [사고 기록] AssuranceAmerica (미국)

> 한 줄 요약: 699만 명 운전면허번호·보험 정보. 직원 계정 탈취 후 파일 복사.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0708-ASSURANCEAMERICA |
| 대상 | AssuranceAmerica (미국) |
| 구분 | 해외 |
| 발생일 | 3.17 |
| 공개일 | 7.8 |
| 유형 | 정보 유출 |
| 피해 | 699만 명 운전면허번호·보험 정보 유출 |
| 원인 | 직원 겨냥 공격으로 계정 탈취 후 시스템 침입 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 자동차보험사 AssuranceAmerica가 고객 699만 명의 운전면허번호·보험 계약·사고 처리 정보가 빠져나갔다고 주 법무장관에 신고했습니다 [공식].
- 3월 17일 침입을 발견했고 6월 15일 조사를 끝낸 뒤 7월 10일부터 통지했습니다. 발견에서 통지까지 넉 달 가까이 걸렸습니다.
- 직원 한 명을 노린 공격이 시작점이었고, 회사는 탈취된 계정을 막았다고만 밝혔습니다.

## 2. 공격 기법

- 공격자가 직원 한 명을 겨냥했고, 회사는 탈취된 자격증명을 비활성화했다고 밝혔습니다. [공식] ([TechCrunch, Another massive data breach exposed millions of drivers' license numbers (2026.07)](https://techcrunch.com/2026/07/08/another-massive-data-breach-exposed-millions-of-drivers-license-numbers/))
- 자격증명을 어떻게 손에 넣었는지(피싱·악성코드 등)는 공개하지 않았습니다. [보도] ([TechCrunch, Another massive data breach exposed millions of drivers' license numbers (2026.07)](https://techcrunch.com/2026/07/08/another-massive-data-breach-exposed-millions-of-drivers-license-numbers/))
- 유출 항목은 이름·연락처·운전면허번호·보험 계약·차량·사고 처리 정보입니다. 인디애나·메인 법무장관 신고 기준 699만 명입니다. [공식] ([TechCrunch, Another massive data breach exposed millions of drivers' license numbers (2026.07)](https://techcrunch.com/2026/07/08/another-massive-data-breach-exposed-millions-of-drivers-license-numbers/))
- Check Point도 직원을 노려 탈취한 자격증명으로 들어온 사고로 정리했습니다. [보도] ([Check Point Research, 13th July Threat Intelligence Report (2026.07)](https://research.checkpoint.com/2026/13th-july-threat-intelligence-report/))

## 3. 재발 방지 점검 포인트

- **직원 계정:** 외부에서 쓰는 업무 계정은 피싱에 강한 MFA(FIDO2 등)로 바꿉니다.
- **대량 조회:** 한 계정이 고객 파일을 대량으로 복사·내려받는 행위를 탐지 규칙으로 잡습니다.
- **보관 데이터:** 운전면허번호처럼 식별번호는 업무에 필요한 범위만 남기고 암호화합니다.

## 참고 자료

- TechCrunch, AssuranceAmerica 699만 명 운전면허번호 유출 (2026.7.8): https://techcrunch.com/2026/07/08/another-massive-data-breach-exposed-millions-of-drivers-license-numbers/
- Check Point Research, 13th July Threat Intelligence Report (2026.7.13): https://research.checkpoint.com/2026/13th-july-threat-intelligence-report/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
