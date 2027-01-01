# [사고 기록] 캘리포니아주 교육부 (위탁 시험기관 ETS, 미국)

> 한 줄 요약: 주 학력평가 위탁기관 ETS의 SFTP에 탈취 계정 하나로 접근, 수백만 명 학생 기록 복사.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1016-CA-DOE-ETS |
| 대상 | 캘리포니아주 교육부 (위탁 시험기관 ETS, 미국) |
| 구분 | 해외 |
| 발생일 | 5.22 |
| 공개일 | 10.16 |
| 유형 | 정보 유출 |
| 피해 | 최근 3개 학년도 재학생 전원 학적·장애 정보 복사 |
| 원인 | 위탁사 ETS SFTP 사이트에 탈취 계정으로 로그인 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 캘리포니아주 교육부(CDE)가 주 학력평가를 맡은 ETS의 파일 전송 사이트에서 학생 기록이 복사됐다고 알렸고, 10월 16일부터 학생 통지를 시작했습니다 [공식].
- 최근 3개 학년도 재학생 전원과 2006년까지의 일부 전학생 기록이 대상입니다. 2025~26학년도 재학생만 570만 명이 넘습니다 [보도].
- 이름·생년월일·주소·학생 ID·인종·모국어·장애·504 지원 여부·시험 결과 등이 포함됐고, 사회보장번호와 보호자 정보는 없었습니다 [공식].

## 2. 공격 기법

- 탈취된 계정 하나로 ETS SFTP 사이트에 로그인해 학생 파일을 복사했습니다. [공식] ([SecurityWeek, One Compromised Login Exposed Millions of California Students' Records (2026.10)](https://securityweek.com/one-compromised-login-exposed-millions-of-california-students-records))
- 접근은 5월 22일부터 9월 18일까지 이어졌고, ETS는 9월 25일에야 이상 활동을 발견했습니다. [공식] ([SecurityWeek, One Compromised Login Exposed Millions of California Students' Records (2026.10)](https://securityweek.com/one-compromised-login-exposed-millions-of-california-students-records))
- 계정이 어떻게 탈취됐는지와 MFA 적용 여부는 밝히지 않았습니다. [보도] ([SecurityWeek, One Compromised Login Exposed Millions of California Students' Records (2026.10)](https://securityweek.com/one-compromised-login-exposed-millions-of-california-students-records))

## 3. 재발 방지 점검 포인트

- **위탁사 파일 전송:** 위탁사 SFTP 계정에 MFA·IP 제한을 계약으로 요구하고, 공용·장기 계정을 없앱니다.
- **더 일찍 잡기:** 4개월 가까이 이어진 접근을 막도록 파일 전송 사이트의 내려받기량·접속 위치 이상을 경보로 묶습니다.
- **데이터 최소화:** 시험 처리에 필요 없는 장애·인종 정보는 위탁사로 넘기지 않거나 보관 기간을 줄입니다.

## 참고 자료

- SecurityWeek, One Compromised Login Exposed Millions of California Students' Records (2026.10): https://securityweek.com/one-compromised-login-exposed-millions-of-california-students-records

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
