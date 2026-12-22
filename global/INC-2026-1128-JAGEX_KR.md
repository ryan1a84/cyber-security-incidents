# [사고 기록] Jagex (룬스케이프, 영국)

> 한 줄 요약: 미공개, OTP 토큰 정보 접근 가능성. 불법 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1128-JAGEX |
| 대상 | Jagex (룬스케이프, 영국) |
| 구분 | 해외 게임사 |
| 발생일 | 11.28 |
| 공개일 | 11.28 |
| 유형 | - |
| 피해 | 미공개, OTP 토큰 정보 접근 가능성 |
| 원인 | 불법 접근, 경로 미공개 |
| 피해 규모 | - |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 계정 공격: 스퀘어 에닉스는 크리덴셜 스터핑 [보도], Jagex는 인증 토큰 정보까지 접근당할 가능성이 있어 전 계정의 인증 토큰을 초기화했습니다 [공식].

## 2. 공격 기법

- 유출 가능 항목은 이메일, 해시 비밀번호, 인증기(authenticator) 토큰 정보입니다. [공식] ([BleepingComputer, RuneScape devs warn players to change passwords (2026.11.30)](https://bleepingcomputer.com/news/security/runescape-devs-warn-players-to-change-their-passwords-after-breach))
- 토큰 정보는 TOTP 공유 비밀키(seed)일 가능성이 높다는 분석이 있습니다(회사 미확인). [추정] ([Start With Identity, Jagex resets RuneScape authenticators (2026.11.28)](https://startwithidentity.com/blog/2026-11-28-jagex-resets-runescape-authenticators-after-breach-exposed-authenticator-token-information/))
- 11월 28일 탐지 직후 로그인 서버를 내렸고, 약 16시간 중단됐습니다. [보도] ([TechRadar, Jagex reveals data breach (2026.12.1)](https://www.techradar.com/pro/security/runescape-developer-jagex-reveals-data-breach-tells-users-to-change-their-passwords-immediately))
- 전 계정 인증 토큰을 초기화하고 로그인 인증을 이메일 코드로 돌렸습니다. [공식] ([BleepingComputer, RuneScape devs warn players to change passwords (2026.11.30)](https://bleepingcomputer.com/news/security/runescape-devs-warn-players-to-change-their-passwords-after-breach))
- 평소 5배 메일이 몰려 Yahoo·AOL이 2FA 메일을 수신 제한했습니다. [보도] ([TechRadar, Jagex reveals data breach (2026.12.1)](https://www.techradar.com/pro/security/runescape-developer-jagex-reveals-data-breach-tells-users-to-change-their-passwords-immediately))
- 침투 경로·공격자·체류 기간은 공개되지 않았습니다. [보도] ([TechRadar, Jagex reveals data breach (2026.12.1)](https://www.techradar.com/pro/security/runescape-developer-jagex-reveals-data-breach-tells-users-to-change-their-passwords-immediately))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 로그인 서버와 OTP 토큰 저장소에 닿는 내부 접근 경로부터 점검합니다.
- **OTP 시드:** 토큰 시드를 계정 DB와 분리하고 별도 키로 암호화합니다. (추정 경로 기준)

## 참고 자료

- TechRadar, Jagex 데이터 침해 (2026.12.1): https://www.techradar.com/pro/security/runescape-developer-jagex-reveals-data-breach-tells-users-to-change-their-passwords-immediately
- BleepingComputer, RuneScape devs warn players to change passwords (2026.11.30): https://bleepingcomputer.com/news/security/runescape-devs-warn-players-to-change-their-passwords-after-breach
- Start With Identity, Jagex resets RuneScape authenticators (2026.11.28): https://startwithidentity.com/blog/2026-11-28-jagex-resets-runescape-authenticators-after-breach-exposed-authenticator-token-information/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
