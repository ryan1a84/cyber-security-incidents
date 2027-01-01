# [사고 기록] Premise Health (미국)

> 한 줄 요약: 환자 276만 명(SSN·진료 정보). 직원이 약 6개월간 회사 데이터 무단 반출(내부자).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-PREMISE-HEALTH |
| 대상 | Premise Health (미국) |
| 구분 | 해외 |
| 발생일 | 3.26 (9.18 발견) |
| 공개일 | 11.12 |
| 유형 | 정보 유출(내부자) |
| 피해 | 환자 276만 명(SSN·진료 정보) |
| 원인 | 직원이 약 6개월간 회사 데이터 무단 반출(내부자) |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 사내 의료 서비스 업체 Premise Health가 직원의 데이터 무단 반출을 공개했습니다 [공식]. 해킹이나 랜섬웨어가 아니라고 했습니다.
- 텍사스 26.2만 명 등 5개 주 신고 합계 약 41.7만 명이고, 전국 합계는 미공개입니다 [보도].
- 후속(12.21): 피해 인원이 276만 명으로 늘어 미국 보건복지부(HHS)에 등재됐습니다 [보도].

## 2. 공격 기법

- 3월 26일경부터 한 직원이 보안 정책을 어기고 회사 데이터를 빼돌렸고, 9월 18일 발견했습니다. [공식] ([BankInfoSecurity, Premise Health Insider Breach Could Affect Millions (2026.11)](https://www.bankinfosecurity.com/premise-health-insider-breach-could-affect-millions-a-33377))
- 회사는 해당 직원의 자격증명과 시스템 접근을 회수하고 해고한 뒤 수사기관에 알렸습니다. [공식] ([BankInfoSecurity, Premise Health Insider Breach Could Affect Millions (2026.11)](https://www.bankinfosecurity.com/premise-health-insider-breach-could-affect-millions-a-33377))
- 반출 방법과 직원 직무는 밝히지 않았습니다. 정당한 계정 권한으로 장기간 반출한 것으로 봤습니다. [추정]

## 3. 재발 방지 점검 포인트

- **직원 조회 권한:** 직무에 필요한 환자 범위만 조회되게 권한을 줄입니다.
- **대량 반출 탐지:** 한 계정의 장기간 대량 조회·다운로드를 DLP·UEBA로 잡습니다. 6개월은 너무 깁니다.

## 참고 자료

- BankInfoSecurity, Premise Health Insider Breach Could Affect Millions (2026.11.12): https://www.bankinfosecurity.com/premise-health-insider-breach-could-affect-millions-a-33377
- HIPAA Journal, Premise Health Insider Data Theft Incident Affects 2.76M Patients (2026.12.21): https://www.hipaajournal.com/premise-health-telecare-corp-enara-health-data-breaches/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
