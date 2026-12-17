# [사고 기록] 로마 사피엔차 대학교 (이탈리아)

> 한 줄 요약: 전산 수일 중단, 학생 약 12만 명 학사 차질. 랜섬웨어 추정(BabLock), 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0203-SAPIENZA |
| 대상 | 로마 사피엔차 대학교 (이탈리아) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.3 |
| 유형 | 랜섬웨어 |
| 피해 | 전산 수일 중단, 학생 약 12만 명 학사 차질 |
| 원인 | 랜섬웨어 추정(BabLock), 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 유럽 최대 규모 대학 가운데 하나인 로마 사피엔차 대학교가 사이버 공격 뒤 전산을 내리고 며칠간 복구했습니다 [공식]. 현지 언론은 랜섬웨어(BabLock)라고 보도했습니다 [보도].

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다.
- 대학은 사이버 공격 뒤 예방 차원에서 시스템을 내렸고, 감염되지 않은 백업으로 복구 중이라고 밝혔습니다. [공식] ([TechCrunch, One of Europe's largest universities knocked offline for days after cyberattack (2026.2)](https://techcrunch.com/2026/02/05/one-of-europes-largest-universities-knocked-offline-for-days-after-cyberattack/))
- 이메일·업무 PC가 일부 제한됐고 홈페이지는 사흘 넘게 접속되지 않았습니다. [보도] ([TechCrunch, One of Europe's largest universities knocked offline for days after cyberattack (2026.2)](https://techcrunch.com/2026/02/05/one-of-europes-largest-universities-knocked-offline-for-days-after-cyberattack/))
- 코리에레 델라 세라는 처음 보는 조직 'Femwar02'가 BabLock(Rorschach) 랜섬웨어를 썼고, 링크를 누르면 72시간 카운트다운이 시작되는 몸값 요구가 왔다고 보도했습니다. [보도] ([TechCrunch, One of Europe's largest universities knocked offline for days after cyberattack (2026.2)](https://techcrunch.com/2026/02/05/one-of-europes-largest-universities-knocked-offline-for-days-after-cyberattack/))
- 찾아본 곳: TechCrunch(대학 SNS 공지·현지 보도 인용), CM-Alliance 2월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 대학처럼 외부 노출 서비스가 많은 곳은 VPN·원격 접속 장비와 관리자 계정을 먼저 점검합니다.
- **복구 준비:** 오프라인·불변(immutable) 백업을 유지하고 학사 시스템 복구 순서를 미리 정해 둡니다.

## 참고 자료

- TechCrunch, One of Europe's largest universities knocked offline for days after cyberattack (2026.2): https://techcrunch.com/2026/02/05/one-of-europes-largest-universities-knocked-offline-for-days-after-cyberattack/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches & Ransomware Attacks (2026.3): https://cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
