# [사고 기록] 닛케이 (직원 구글·MS 메일 계정, 일본)

> 한 줄 요약: 직원 메일 계정 2개 탈취, 1,646명 정보 노출과 피싱 메일 약 9천 통 발송. 계정 탈취 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1004-NIKKEI-MAIL-ACCOUNTS |
| 대상 | 닛케이 (직원 구글·MS 메일 계정, 일본) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 10.4 |
| 유형 | 정보 유출 |
| 피해 | 직원·거래처 1,646명 이름·메일, 피싱 메일 약 9천 통 |
| 원인 | 직원 구글 워크스페이스·M365 계정 탈취, 탈취 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 닛케이가 일요일 공지로 직원 메일 계정 두 건의 침해를 공개했습니다 [공식].
- 7월 말 구글 워크스페이스 계정이 뚫려 직원·거래처 최대 1,646명의 이름·메일 주소가 노출됐고, 8월 초 구글 알림으로 알았습니다 [공식].
- 9월에는 Microsoft 365 계정이 뚫려 9월 30일 악성 사이트 링크가 든 피싱 메일 약 9천 통이 사내 직원과 취재원에게 발송됐습니다 [공식].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 두 계정 모두 비밀번호를 바꿨고 이후 무단 로그인은 확인되지 않았다고 밝혔습니다. [공식] ([BleepingComputer, Nikkei discloses breaches of employees' Microsoft, Google email accounts (2026.10.6)](https://www.bleepingcomputer.com/news/security/nikkei-discloses-breaches-of-employees-microsoft-google-email-accounts/))
- 계정이 어떻게 탈취됐는지(피싱·비밀번호 재사용·MFA 여부)와 두 건의 연관성은 공개되지 않았습니다. [보도] ([BleepingComputer, Nikkei discloses breaches of employees' Microsoft, Google email accounts (2026.10.6)](https://www.bleepingcomputer.com/news/security/nikkei-discloses-breaches-of-employees-microsoft-google-email-accounts/))
- 찾아본 곳: 닛케이 공지를 인용한 BleepingComputer 보도, 같은 회사 10월 후속 공지 보도.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 업무 메일 계정에 피싱에 강한 MFA(FIDO 키 등)를 강제하고 외부 접속 조건을 제한합니다.
- **메일 계정 악용:** 한 계정에서 짧은 시간에 대량 발송이 일어나면 자동으로 발송을 막고 세션을 끊습니다.

## 참고 자료

- BleepingComputer, Nikkei discloses breaches of employees' Microsoft, Google email accounts (2026.10.6): https://www.bleepingcomputer.com/news/security/nikkei-discloses-breaches-of-employees-microsoft-google-email-accounts/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
