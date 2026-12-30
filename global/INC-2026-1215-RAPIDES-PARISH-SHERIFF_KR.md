# [사고 기록] 래피즈 패리시 보안관실 (루이지애나주, 미국)

> 한 줄 요약: 수용자 조회 웹사이트 중단, 다른 서버 확산 없음. IIS 서버의 .NET Framework 취약점 NemesIIS 무인증 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-RAPIDES-PARISH-SHERIFF |
| 대상 | 래피즈 패리시 보안관실 (루이지애나주, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 12.15 |
| 유형 | 무단 접근 |
| 피해 | 수용자 조회 웹사이트 중단, 다른 서버 확산 없음 |
| 원인 | IIS 서버의 .NET Framework 취약점 NemesIIS 무인증 악용 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 루이지애나주 래피즈 패리시 보안관실은 주 경찰로부터 공격 대상이 됐다는 통보를 받고 대외 수용자 조회 웹사이트를 내렸다고 12월 15일 밝혔습니다. [보도]
- 서버는 격리됐고 다른 서버로 번지지 않았습니다. 대체 서버를 준비하는 동안 조회 서비스는 닫혀 있습니다. [보도]

## 2. 공격 기법

- 공격자는 NemesIIS 취약점을 악용했습니다. 아이디와 비밀번호, 직원의 조작 없이 취약한 서버에 접근할 수 있는 결함입니다. [보도] ([KALB, Rapides Parish inmate inquiry website locked down due to cyber threat (2026.12)](https://www.kalb.com/2026/12/16/rapides-inmate-inquiry-website-locked-down-due-cyber-threat/))
- 주 경찰 사이버수사대가 12월 8일 경보를 냈고 같은 날 Microsoft 패치가 나왔습니다. 보안관실은 이후 추가 패치를 적용했다고 밝혔습니다. [보도] ([KALB, Rapides Parish inmate inquiry website locked down due to cyber threat (2026.12)](https://www.kalb.com/2026/12/16/rapides-inmate-inquiry-website-locked-down-due-cyber-threat/))
- 찾아본 곳: KALB.

## 3. 재발 방지 점검 포인트

- **경보 당일 패치:** 무인증 원격 코드 실행 취약점은 경보를 받은 날 패치하거나 서버를 인터넷에서 내립니다.
- **조회 서버 분리:** 수용자 조회처럼 공개하는 서버에는 필요한 정보 사본만 두고 내부 시스템과 직접 연결하지 않습니다.

## 참고 자료

- KALB, Rapides Parish inmate inquiry website locked down due to cyber threat (2026.12.15): https://www.kalb.com/2026/12/16/rapides-inmate-inquiry-website-locked-down-due-cyber-threat/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
