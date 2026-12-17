# [사고 기록] Wizz Air (항공, 헝가리)

> 한 줄 요약: 고객 이메일·비밀번호 해시(인원 미공개). 불법 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1214-WIZZ-AIR |
| 대상 | Wizz Air (항공, 헝가리) |
| 구분 | 해외 |
| 발생일 | 12.10 탐지 |
| 공개일 | 12.14 |
| 유형 | 정보 유출 |
| 피해 | 고객 이메일·비밀번호 해시(인원 미공개) |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 헝가리 저비용 항공사 Wizz Air가 고객 이메일과 비밀번호 해시 유출을 알렸습니다 [보도].
- 같은 주 APEXX 경유 항공사 사고와는 별개로 보도됐습니다 [보도].

## 2. 공격 기법

- 12월 10일 침입을 탐지했고 이메일 주소와 비밀번호 해시가 나갔으며 카드 정보는 없었습니다. [보도] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))
- 침투 방법·취약점 종류는 미공개이고 APEXX 사고와의 관련성도 언급되지 않았습니다. 찾아본 곳: SecurityWeek. [보도] ([SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12)](https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 회원 DB에 닿는 웹·API 경로와 관리자 계정부터 점검합니다.
- **해시 유출:** 해시 알고리즘(솔트·반복 횟수)을 점검하고 영향 계정의 비밀번호 재설정을 강제합니다.

## 참고 자료

- SecurityWeek, Five European Airlines Disclose Customer Data Breaches (2026.12.14): https://www.securityweek.com/five-european-airlines-disclose-customer-data-breaches/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
