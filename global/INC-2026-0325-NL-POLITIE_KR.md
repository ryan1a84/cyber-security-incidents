# [사고 기록] 네덜란드 경찰 (네덜란드)

> 한 줄 요약: 네덜란드 경찰이 피싱으로 시스템 침해를 당했으나 SOC가 빠르게 차단.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0325-NL-POLITIE |
| 대상 | 네덜란드 경찰 (네덜란드) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.25 |
| 유형 | 피싱 침해 |
| 피해 | 피싱으로 시스템 침해, 시민·수사 정보 영향 없음 |
| 원인 | 직원 대상 피싱 공격 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 네덜란드 경찰이 3월 25일 피싱 공격으로 시스템이 침해됐다고 발표했습니다 [공식].
- 보안관제센터(SOC)가 빠르게 탐지해 공격자 접근을 막았고, 시민 정보와 수사 정보는 노출되지 않았다고 밝혔습니다 [공식].

## 2. 공격 기법

- 경찰은 "피싱 공격의 표적이 됐다"고 밝히고 영향은 제한적인 것으로 보인다고 했습니다. [공식] ([BleepingComputer, Dutch police discloses security breach after phishing attack (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-police-discloses-security-breach-after-phishing-attack/))
- 어떤 시스템·계정이 뚫렸는지, 직원 정보 노출 여부는 공개하지 않았습니다. [보도] ([BleepingComputer, Dutch police discloses security breach after phishing attack (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-police-discloses-security-breach-after-phishing-attack/))

## 3. 재발 방지 점검 포인트

- **직원 피싱:** 업무 계정에 피싱 방지 MFA를 걸어 자격증명이 털려도 로그인이 안 되게 합니다. (추정 경로 기준)
- **빠른 차단:** 의심 로그인 탐지 시 세션 강제 종료·계정 잠금을 자동화합니다.

## 참고 자료

- BleepingComputer, Dutch police discloses security breach after phishing attack (2026.3.27): https://www.bleepingcomputer.com/news/security/dutch-police-discloses-security-breach-after-phishing-attack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
