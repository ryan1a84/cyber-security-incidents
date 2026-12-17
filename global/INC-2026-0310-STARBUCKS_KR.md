# [사고 기록] 스타벅스 직원 포털 Partner Central (미국)

> 한 줄 요약: 직원 포털 사칭 사이트로 계정 889개 탈취, 직원 SSN·계좌번호 유출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0310-STARBUCKS |
| 대상 | 스타벅스 직원 포털 Partner Central (미국) |
| 구분 | 해외 |
| 발생일 | 1.19 |
| 공개일 | 3.10 |
| 유형 | 정보 유출 |
| 피해 | 직원 계정 889개, SSN·계좌 정보 유출 |
| 원인 | Partner Central 사칭 사이트로 직원 자격증명 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 스타벅스가 3월 10일 메인주 법무장관에 직원 정보 유출을 신고하고 당사자에게 통지했습니다 [공식].
- 직원 포털 Partner Central 계정 889개가 뚫렸고, 고객 정보는 영향이 없다고 밝혔습니다 [공식].

## 2. 공격 기법

- 공격자는 Partner Central을 사칭한 웹사이트로 직원 로그인 정보를 손에 넣었습니다. [공식] ([BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3)](https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/))
- 무단 접근은 1월 19일부터 2월 11일까지 이어졌고, 회사는 2월 6일 사고를 알아챘습니다. [공식] ([BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3)](https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/))
- 유출 항목은 이름·SSN·생년월일·금융 계좌·라우팅 번호입니다. [공식] ([BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3)](https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/))
- 발견 뒤 접근 차단까지 5일이 걸린 이유는 밝히지 않았습니다. [보도] ([BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3)](https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/))

## 3. 재발 방지 점검 포인트

- **직원 포털 피싱:** 급여·인사 포털에 피싱 방지 MFA(FIDO2)를 걸어 비밀번호만으로는 로그인하지 못하게 합니다.
- **사칭 도메인 감시:** 포털 이름을 흉내 낸 도메인을 탐지·차단하고, 새 기기·새 위치 로그인을 경보로 올립니다.
- **피해 줄이기:** 포털 화면에서 SSN·계좌번호는 가려서 보여 줍니다.

## 참고 자료

- BleepingComputer, Starbucks discloses data breach affecting hundreds of employees (2026.3.13): https://www.bleepingcomputer.com/news/security/starbucks-discloses-data-breach-affecting-hundreds-of-employees/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
