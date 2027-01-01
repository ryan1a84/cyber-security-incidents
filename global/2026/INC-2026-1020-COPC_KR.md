# [사고 기록] Central Ohio Primary Care (미국)

> 한 줄 요약: 약 135만 명(SSN·금융·건강 정보). 보이스피싱으로 자격증명 탈취 후 파일 반출(Chaos 게시).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1020-COPC |
| 대상 | Central Ohio Primary Care (미국) |
| 구분 | 해외 |
| 발생일 | 8월 (8.25 차단) |
| 공개일 | 10.20 |
| 유형 | 랜섬웨어 |
| 피해 | 약 135만 명(SSN·금융·건강 정보) |
| 원인 | 보이스피싱으로 자격증명 탈취 후 파일 반출(Chaos 게시) |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 오하이오 1차 진료 그룹 COPC가 8월 공격으로 환자·직원 정보가 유출됐다고 알렸습니다 [공식]. HHS 신고 인원은 1,351,650명입니다 [보도].
- 랜섬웨어 그룹 Chaos가 유출 사이트에 COPC를 올렸다가 내렸습니다 [보도].

## 2. 공격 기법

- 공격자는 8월 보이스피싱(vishing)으로 자격증명을 얻어 내부 시스템에 들어왔습니다. [보도] ([HIPAA Journal, Central Ohio Primary Care Physicians Data Breach Affects 1.4 Million Patients (2026.10)](https://www.hipaajournal.com/central-ohio-primary-care-physicians-data-breach/))
- 무단 접근은 8월 25일 탐지·차단됐고, 파일에 이름·주소·SSN·금융·건강 정보가 있었습니다. [보도] ([HIPAA Journal, Central Ohio Primary Care Physicians Data Breach Affects 1.4 Million Patients (2026.10)](https://www.hipaajournal.com/central-ohio-primary-care-physicians-data-breach/))

## 3. 재발 방지 점검 포인트

- **헬프데스크:** 전화로 온 비밀번호 초기화·MFA 재등록 요청은 별도 채널로 본인 확인합니다.
- **로그인 탐지:** 초기화 직후 새 기기·새 위치 로그인과 대량 파일 접근을 묶어 탐지합니다.

## 참고 자료

- HIPAA Journal, Central Ohio Primary Care Physicians Data Breach Affects 1.4 Million Patients (2026.10.20): https://www.hipaajournal.com/central-ohio-primary-care-physicians-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
