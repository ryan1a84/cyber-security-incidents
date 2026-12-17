# [사고 기록] BeyondTrust 원격지원 RCE 대량 악용 CVE-2026-1731 (여러 나라)

> 한 줄 요약: 5개국 여러 업종 침투, 랜섬웨어 사전 거점. 원격지원 RCE(CVE-2026-1731) PoC 공개 하루 만에 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0212-BEYONDTRUST |
| 대상 | BeyondTrust 원격지원 RCE 대량 악용 CVE-2026-1731 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.12 |
| 유형 | 취약점 악용 |
| 피해 | 5개국 여러 업종 침투, 랜섬웨어 사전 거점 |
| 원인 | 원격지원 RCE(CVE-2026-1731) PoC 공개 하루 만에 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- BeyondTrust Remote Support(RS)·Privileged Remote Access(PRA)의 인증 없는 원격 코드 실행 취약점이 PoC 공개 하루 만에 대량 악용됐습니다 [보도]. 미국 CISA는 이 취약점이 랜섬웨어 공격에 쓰였다고 KEV 항목을 갱신했습니다 [공식].

## 2. 공격 기법

- CVE-2026-1731(CVSS 9.9)은 인증 없는 공격자가 조작한 요청으로 OS 명령을 실행할 수 있는 취약점으로, BeyondTrust가 2월 초 패치를 냈습니다. [공식] ([The Hacker News, Researchers Observe In-the-Wild Exploitation of BeyondTrust CVE-2026-1731 (2026.2)](https://thehackernews.com/2026/02/researchers-observe-in-wild.html))
- 2월 10일 PoC가 공개됐고 24시간 안에 실제 악용이 시작됐습니다. [보도] ([SecurityWeek, BeyondTrust Vulnerability Exploited in Ransomware Attacks (2026.2)](https://www.securityweek.com/beyondtrust-vulnerability-exploited-in-ransomware-attacks/amp/))
- watchTowr가 처음 악용을 관측했고, 공격자는 get_portal_info 엔드포인트로 회사 식별값을 얻은 뒤 WebSocket 채널을 열었습니다. [보도] ([The Hacker News, Researchers Observe In-the-Wild Exploitation of BeyondTrust CVE-2026-1731 (2026.2)](https://thehackernews.com/2026/02/researchers-observe-in-wild.html))
- CISA는 2월 13일 KEV에 추가했고, 이후 랜섬웨어 악용 표시를 달았습니다. [공식] ([SecurityWeek, BeyondTrust Vulnerability Exploited in Ransomware Attacks (2026.2)](https://www.securityweek.com/beyondtrust-vulnerability-exploited-in-ransomware-attacks/amp/))
- 팔로알토 네트웍스는 미국·캐나다·호주·독일·프랑스의 금융·의료·교육·법률·유통 기관에서 정찰·데이터 탈취·SparkRAT·VShell 설치를 관측했습니다. [보도] ([SecurityWeek, BeyondTrust Vulnerability Exploited in Ransomware Attacks (2026.2)](https://www.securityweek.com/beyondtrust-vulnerability-exploited-in-ransomware-attacks/amp/))

## 3. 재발 방지 점검 포인트

- **원격지원 서버:** 자체 설치형 RS·PRA는 즉시 패치하고, 인터넷 노출을 필요한 범위로 줄입니다.
- **더 일찍 잡기:** 원격지원 서버에서 생기는 새 프로세스·RMM 도구 설치·웹셸 생성을 탐지합니다.
- **피해 줄이기:** 원격지원 서버가 쓰는 계정의 권한을 줄이고 내부망 이동 경로를 막습니다.

## 참고 자료

- The Hacker News, Researchers Observe In-the-Wild Exploitation of BeyondTrust CVE-2026-1731 (2026.2): https://thehackernews.com/2026/02/researchers-observe-in-wild.html
- SecurityWeek, BeyondTrust Vulnerability Exploited in Ransomware Attacks (2026.2): https://www.securityweek.com/beyondtrust-vulnerability-exploited-in-ransomware-attacks/amp/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
