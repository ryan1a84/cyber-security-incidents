# [사고 기록] Endesa·Energía XXI (스페인)

> 한 줄 요약: 고객 신분증번호(DNI)·IBAN 등 유출. 침해된 내부 계정으로 상용 플랫폼 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0112-ENDESA |
| 대상 | Endesa·Energía XXI (스페인) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.12 |
| 유형 | 정보 유출 |
| 피해 | 계약 고객 DNI·IBAN 등 유출(판매 주장 2천만 건) |
| 원인 | 침해된 내부 계정으로 상용 플랫폼 무단 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 스페인 최대 전력사 Endesa와 계열 판매사 Energía XXI가 상용(commercial) 플랫폼 무단 접근으로 에너지 계약 고객 개인정보가 샜다고 고객에게 알렸습니다 [공식]. 공격자는 2천만 건이라며 판매에 나섰습니다 [주장].

## 2. 공격 기법

- 상용 플랫폼에서 비정상적이고 부당한 접근을 탐지했고, 침해된 내부 계정의 접근을 막은 뒤 로그를 분석했습니다. [공식] ([BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1)](https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/))
- 유출 항목은 신원·연락처·신분증번호(DNI)·계약 정보·IBAN 등 결제 정보이며, 비밀번호는 포함되지 않았다고 했습니다. [공식] ([BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1)](https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/))
- 공격자는 약 2천만 건(SQL 약 1TB)이라며 샘플을 올리고 단독 구매자에게 팔겠다고 했습니다. [주장] ([BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1)](https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/))
- 내부 계정이 어떻게 침해됐는지는 공개되지 않았습니다. [보도] ([BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1)](https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/))

## 3. 재발 방지 점검 포인트

- **내부 계정 인증:** 고객 DB에 닿는 업무 플랫폼 계정에 MFA를 걸고 접속 위치를 제한합니다. (추정 경로 기준)
- **대량 조회 탐지:** 한 계정의 대량 조회·내보내기를 실시간으로 잡습니다.
- **민감 항목 분리:** DNI·IBAN은 따로 암호화하고 조회 화면에서 마스킹합니다.

## 참고 자료

- BleepingComputer, Spanish energy giant Endesa discloses data breach affecting customers (2026.1): https://www.bleepingcomputer.com/news/security/spanish-energy-giant-endesa-discloses-data-breach-affecting-customers/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
