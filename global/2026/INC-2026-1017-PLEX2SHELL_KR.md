# [사고 기록] Plex2Shell (여러 나라)

> 한 줄 요약: 피해 서버 수 미공개, 채굴기·프록시 설치. PoC 공개 하루 만에 미패치 Plex 서버 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1017-PLEX2SHELL |
| 대상 | Plex2Shell (여러 나라) |
| 구분 | 해외 |
| 발생일 | 10.17 |
| 공개일 | 10.17 |
| 유형 | 취약점 대량 악용 |
| 피해 | 피해 서버 수 미공개, 채굴기·프록시 설치 |
| 원인 | PoC 공개 하루 만에 무인증 RCE 체인 악용 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Plex Media Server 취약점 4개를 엮은 무인증 원격 코드 실행 체인(Plex2Shell)의 PoC가 10월 16일 공개됐고, 이튿날 실제 악용이 관측됐습니다 [보도].
- Plex는 9월 1일 수정판을 내고 업데이트를 권고했었습니다 [보도].
- 피해 서버 수는 공개되지 않았습니다.

## 2. 공격 기법

- CVE-2026-96652·96654·96655·96656을 엮으면 인증 없이 Plex 서비스 권한으로 코드를 실행할 수 있습니다. [보도] ([SecurityWeek, Plex2Shell Exploit Chain Weaponized Against Plex Servers Hours After Disclosure (2026.10.19)](https://www.securityweek.com/plex2shell-exploit-chain-weaponized-against-plex-servers-hours-after-disclosure/))
- 취약 버전으로 허니팟을 운영하던 연구자가 10월 17일 첫 악용을 관측했습니다. [보도] ([SecurityWeek, Plex2Shell Exploit Chain Weaponized Against Plex Servers Hours After Disclosure (2026.10.19)](https://www.securityweek.com/plex2shell-exploit-chain-weaponized-against-plex-servers-hours-after-disclosure/))
- 공격자는 XMRig 기반 채굴기와 프록시 프로그램(myawesomeproxy)을 설치했습니다. 연구자는 가정용 IP가 기업 VPN·메일 접근에 악용될 수 있다고 경고했습니다. [보도] ([SecurityWeek, Plex2Shell Exploit Chain Weaponized Against Plex Servers Hours After Disclosure (2026.10.19)](https://www.securityweek.com/plex2shell-exploit-chain-weaponized-against-plex-servers-hours-after-disclosure/))

## 3. 재발 방지 점검 포인트

- **노출 서버:** 인터넷에 연 Plex 서버를 최신판으로 올리고, 원격 접근이 필요 없으면 닫습니다.
- **PoC 공개 대응:** PoC 공개 시점을 패치 마감 기준으로 삼습니다.
- **감염 확인:** 채굴 프로세스와 낯선 프록시 통신을 점검합니다.

## 참고 자료

- SecurityWeek, Plex2Shell Exploit Chain Weaponized Against Plex Servers Hours After Disclosure (2026.10.19): https://www.securityweek.com/plex2shell-exploit-chain-weaponized-against-plex-servers-hours-after-disclosure/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
