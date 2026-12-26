# [사고 기록] OhioHealth (병원 그룹, 오하이오주, 미국)

> 한 줄 요약: 환자·의료진 약 300만 명 사회보장번호·의무기록번호 등. 자사와 업무 위탁사 시스템 침입, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1218-OHIOHEALTH |
| 대상 | OhioHealth (병원 그룹, 오하이오주, 미국) |
| 구분 | 해외 |
| 발생일 | 7.20~7.24 |
| 공개일 | 12.18 |
| 유형 | 정보 유출 |
| 피해 | 환자·의료진 약 300만 명 사회보장번호·의무기록번호 등 |
| 원인 | 자사와 업무 위탁사 시스템 침입, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 오하이오주 콜럼버스의 병원 그룹 OhioHealth는 12월 18일 환자, 의사, 전문간호사 등 약 300만 명에게 개인정보 유출을 통지한다고 밝혔습니다. [보도]
- 침입자는 7월 20일부터 24일까지 OhioHealth와 이름을 밝히지 않은 업무 위탁사의 시스템에 접근해 정보를 복사했습니다. 이름, 생년월일, 사회보장번호, 의료진 이름, 의무기록번호가 포함되고 일부는 임상 정보도 나갔습니다. [보도]
- 진료는 중단되지 않았고 악용 정황은 없다고 했습니다. 신용 모니터링을 무료로 제공합니다. [보도]

## 2. 공격 기법

- 이상 활동은 7월 22일 발견됐지만 침입자는 7월 24일까지 접근했습니다. 개인정보 포함 여부는 11월 2일에야 확정됐습니다. [보도] ([Becker's Hospital Review, OhioHealth notifies 3 million patients, providers of data breach (2026.12)](https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/ohiohealth-notifies-3-million-patients-providers-of-data-breach/))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Becker's Hospital Review, OhioHealth notifies 3 million patients, providers of data breach (2026.12)](https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/ohiohealth-notifies-3-million-patients-providers-of-data-breach/))
- 찾아본 곳: Becker's Hospital Review.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 이상 활동을 발견하면 그날 위탁사 연결까지 함께 끊도록 격리 절차를 바꿉니다.
- **개인정보 위치 파악:** 어느 파일 서버에 사회보장번호가 있는지 미리 목록으로 만들어 유출 범위 확인에 걸리는 시간을 줄입니다.

## 참고 자료

- Becker's Hospital Review, OhioHealth notifies 3 million patients, providers of data breach (2026.12.18): https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/ohiohealth-notifies-3-million-patients-providers-of-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
