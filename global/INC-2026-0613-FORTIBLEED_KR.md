# [사고 기록] FortiBleed FortiGate 계정 탈취 (194개국)

> 한 줄 요약: FortiGate 약 8.7만 대 관리자·VPN 계정 노출. 유출 계정 대입과 해시 크래킹, 랜섬웨어 초기 접근으로 이어짐.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0613-FORTIBLEED |
| 대상 | FortiBleed FortiGate 계정 탈취 (194개국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 6.13 |
| 유형 | 침해 캠페인 |
| 피해 | FortiGate 약 8.7만 대 관리자·VPN 계정 노출 |
| 원인 | 유출·인포스틸러 계정 대입, 장비 해시 오프라인 크래킹 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 6월 13일 보안 연구자 Bob Diachenko가 FortiGate 방화벽 약 7.4만 대의 자격증명이 담긴 데이터셋을 처음 공개했습니다 [보도].
- 194개국 조직, 2.16만 개 이상 도메인이 포함됐습니다 [보도].
- 10월 6일 FBI와 미 비밀경호국(USSS)은 공격이 계속되고 있다고 공동 경고했고, SOCRadar 집계로 8.66만 대 이상이 침해됐다고 인용했습니다 [공식].
- 이 경로로 얻은 접근이 초기 접근 브로커를 거쳐 INC/Lynx·Payload 랜섬웨어 계열에 넘어갔습니다 [공식].

## 2. 공격 기법

- 이전 Fortinet 유출 덤프와 인포스틸러 로그의 계정을 재사용하고 SSL VPN 포털에 크리덴셜 스터핑·패스워드 스프레이를 했습니다. [공식] ([FBI·USSS, FortiBleed Operations Continue Targeting Exposed Systems Leading to Reports of Lockouts (2026.10.6)](https://www.ic3.gov/CSA/2026/261006.pdf))
- FortiOS 사용자 DB의 해시를 빼내 분산 GPU 클러스터(Hashcat·Hashtopolis)로 오프라인 크래킹했고, 구형 SHA-256 저장 방식이 크래킹을 쉽게 했습니다. [공식] ([FBI·USSS, FortiBleed Operations Continue Targeting Exposed Systems Leading to Reports of Lockouts (2026.10.6)](https://www.ic3.gov/CSA/2026/261006.pdf))
- 약 32만 대를 상대로 11.6억 번의 로그인 시도가 있었고, 데이터셋은 FortiGate 설정 파일에서 나온 것으로 추정됩니다. [보도] ([Recorded Future, FortiBleed Campaign Exposing Credentials for 73,932 FortiGate Systems (2026.6.24)](https://www.recordedfuture.com/blog/critical-fortibleed-campaign))
- 업그레이드한 장비도 관리자가 다시 로그인하기 전까지 구형 해시가 남았습니다. [보도] ([Arctic Wolf, Active FortiBleed Campaign Impacting Fortinet Devices Across 194 Countries (2026.6.17)](https://arcticwolf.com/resources/blog/active-fortibleed-campaign-impacting-fortinet-devices-across-194-countries/))
- 침입 뒤 새 계정을 만들고 원래 관리자 계정 비밀번호를 바꾸거나 지워 관리자를 잠갔습니다. [공식] ([FBI·USSS, FortiBleed Operations Continue Targeting Exposed Systems Leading to Reports of Lockouts (2026.10.6)](https://www.ic3.gov/CSA/2026/261006.pdf))

## 3. 재발 방지 점검 포인트

- **관리·VPN 접속:** 인터넷 관리 화면을 닫고 VPN·관리자 계정에 피싱 방지형 MFA를 겁니다.
- **해시 저장:** FortiOS 7.2.11 이상에서 PBKDF2로 바꾸고 구형 해시를 지운 뒤 비밀번호를 재설정합니다.
- **계정 점검:** 낯선 관리자 계정·REST API 키를 지우고 설정을 정상본과 비교합니다.

## 참고 자료

- Recorded Future, FortiBleed Campaign Exposing Credentials for 73,932 FortiGate Systems (2026.6.24): https://www.recordedfuture.com/blog/critical-fortibleed-campaign
- Arctic Wolf, Active FortiBleed Campaign Impacting Fortinet Devices Across 194 Countries (2026.6.17): https://arcticwolf.com/resources/blog/active-fortibleed-campaign-impacting-fortinet-devices-across-194-countries/
- FBI·USSS, FortiBleed Operations Continue Targeting Exposed Systems Leading to Reports of Lockouts (2026.10.6): https://www.ic3.gov/CSA/2026/261006.pdf

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
