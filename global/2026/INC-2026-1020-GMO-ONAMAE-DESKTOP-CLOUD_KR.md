# [사고 기록] GMO인터넷 (오나마에닷컴 데스크톱 클라우드, 일본)

> 한 줄 요약: 오나마에닷컴 데스크톱 클라우드 고객 서버 최대 2.7만 대에 악성 프로그램, 서비스 전면 중단. 5천만 달러 요구 보도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1020-GMO-ONAMAE-DESKTOP-CLOUD |
| 대상 | GMO인터넷 (오나마에닷컴 데스크톱 클라우드, 일본) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 10.20 |
| 유형 | 랜섬웨어 |
| 피해 | 고객 서버 최대 26,739대 악성 프로그램, 전 요금제 중단 |
| 원인 | 고객 환경에 악성 프로그램 설치, 경로 미공개(2년 전 지적 취약점 보도) |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- GMO인터넷이 10월 20일 오나마에닷컴 데스크톱 클라우드 일부 고객 환경에 외부인이 악성 프로그램을 설치했다고 확인했습니다 [공식].
- 최대 26,739대 고객 서버가 영향을 받았고, 10월 21일 새벽 4시부터 서버를 차례로 내려 전 요금제가 멈췄습니다 [공식].
- 고객사 정보 유출 경고가 이어졌고, 공격자가 5천만 달러를 요구했으나 지불하지 않았다는 보도가 있습니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 침투 방법과 악성 프로그램 종류는 BleepingComputer 보도 시점에 공개되지 않았습니다. [보도] ([BleepingComputer, Japan's Onamae Desktop Cloud hacked, up to 27,000 servers affected (2026.10.21)](https://bleepingcomputer.com/news/security/japans-onamae-desktop-cloud-hacked-up-to-27-000-servers-affected))
- 회사는 2년 전 지적된 취약점을 제대로 고치지 않았다며 사과했다고 Comparitech가 정리했습니다. [보도] ([Comparitech, Ransomware roundup: October 2026 (2026.11)](https://www.comparitech.com/news/ransomware-roundup-october-2026/))
- 찾아본 곳: 회사 공지를 다룬 BleepingComputer 보도, Comparitech 10월 랜섬웨어 정리(원 사과문은 열지 못함).

## 3. 재발 방지 점검 포인트

- **지적된 취약점:** 외부 지적·점검에서 나온 취약점은 조치 기한과 재점검을 두고 끝까지 추적합니다. (추정 경로 기준)
- **고객 환경 격리:** 데스크톱 클라우드 관리 계층에서 여러 고객 서버로 동시에 프로그램을 배포할 수 없게 권한을 나눕니다.
- **피해 줄이기:** 고객 서버 백업을 관리 계층과 다른 권한으로 격리 보관합니다.

## 참고 자료

- BleepingComputer, Japan's Onamae Desktop Cloud hacked, up to 27,000 servers affected (2026.10.21): https://bleepingcomputer.com/news/security/japans-onamae-desktop-cloud-hacked-up-to-27-000-servers-affected
- Comparitech, Ransomware roundup: October 2026 (2026.11): https://www.comparitech.com/news/ransomware-roundup-october-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
