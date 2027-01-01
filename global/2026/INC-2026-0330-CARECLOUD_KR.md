# [사고 기록] CareCloud (미국)

> 한 줄 요약: 의료 IT 업체 EHR 환경 1곳 8시간 장애, 환자 정보 반출. 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0330-CARECLOUD |
| 대상 | CareCloud (미국) |
| 구분 | 해외 |
| 발생일 | 3.16 |
| 공개일 | 3.30 |
| 유형 | 정보 유출 |
| 피해 | 전자의무기록(EHR) 환경 1곳 8시간 장애, 환자 정보 반출 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 의료 IT 업체 CareCloud가 SEC 신고에서 3월 16일 해커가 IT 인프라에 접근했다고 밝혔습니다 [공식].
- 6개 전자의무기록(EHR) 환경 가운데 1곳이 약 8시간 장애를 겪었고, 고객 의료기관의 환자 기록이 있는 환경입니다 [공식].
- 피해 인원은 조사 중이라 규모는 '작음(미공개)'으로 적었습니다. 공개일은 첫 보도 기준이며 8-K 제출일은 확인하지 못했습니다 [추정].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([BleepingComputer, Healthcare tech firm CareCloud says hackers stole patient data (2026.3)](https://www.bleepingcomputer.com/news/security/healthcare-tech-firm-carecloud-says-hackers-stole-patient-data/))
- 찾아본 곳: CareCloud SEC 신고를 다룬 BleepingComputer 보도. 랜섬웨어 조직의 범행 주장도 없었습니다. [보도] ([BleepingComputer, Healthcare tech firm CareCloud says hackers stole patient data (2026.3)](https://www.bleepingcomputer.com/news/security/healthcare-tech-firm-carecloud-says-hackers-stole-patient-data/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 여러 의료기관 EHR을 한곳에서 운영하는 환경은 고객별로 망과 관리 계정을 나눠 한 곳 침해가 번지지 않게 합니다.
- **반출 탐지:** EHR DB의 대량 조회·외부 전송을 실시간 경보로 올립니다.

## 참고 자료

- BleepingComputer, Healthcare tech firm CareCloud says hackers stole patient data (2026.3.30): https://www.bleepingcomputer.com/news/security/healthcare-tech-firm-carecloud-says-hackers-stole-patient-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
