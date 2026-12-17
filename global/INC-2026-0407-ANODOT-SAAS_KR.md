# [사고 기록] Anodot 연동 고객사 (여러 나라)

> 한 줄 요약: 한 분석 SaaS를 거쳐 여러 회사 Snowflake·BigQuery 데이터 유출. 토큰 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0407-ANODOT-SAAS |
| 대상 | Anodot 연동 고객사 (여러 나라) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.7 |
| 유형 | 공급망 |
| 피해 | Snowflake·BigQuery 고객 데이터 연쇄 유출 |
| 원인 | 분석 SaaS(Anodot) 침해로 고객 인증 토큰 탈취 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 클라우드 분석·이상탐지 SaaS인 Anodot이 뚫려, 고객사가 연동해 둔 Snowflake 등 데이터 웨어하우스 토큰이 넘어갔습니다 [보도]. Rockstar Games·Vimeo가 피해를 확인했고 [공식], 공격 그룹은 하류 피해 기업을 하나씩 협박했습니다 [보도].

## 2. 공격 기법

- 4월 7일 SaaS 연동 업체 침해로 인증 토큰을 빼앗긴 Snowflake 고객 다수의 데이터가 털렸다는 보도가 나왔습니다. [보도] ([CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in April 2026 (2026.5)](https://cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-april-2026))
- 공격자는 Anodot에서 훔친 인증 토큰으로 고객 환경(주로 Snowflake)에 접속해 여러 조직의 데이터를 빼냈습니다. [보도] ([BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28)](https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/))
- Anodot은 같은 달 초 S3·Kinesis·Snowflake 연동이 데이터를 못 가져오는 장애를 겪었습니다. [보도] ([Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13)](https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again))
- 토큰을 쓴 접속은 Snowflake와 피해 회사 모두에 정상 내부 사용자처럼 보였습니다. [보도] ([Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13)](https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again))
- Vimeo는 일부 고객 이메일과 기술 데이터·영상 제목·메타데이터가 조회됐다고 확인하고 Anodot 자격증명과 연동을 모두 끊었습니다. [공식] ([BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28)](https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/))
- ShinyHunters는 Vimeo의 Snowflake·BigQuery 데이터를 가졌다며 4월 30일을 시한으로 협박했습니다. [주장] ([BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28)](https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/))

## 3. 재발 방지 점검 포인트

- **SaaS 연동 토큰:** 외부 분석·모니터링 도구에 준 클라우드 DB 토큰을 목록으로 관리하고 권한·유효기간을 최소화합니다.
- **연동 계정 감시:** 연동 계정의 대량 조회·새 IP 접속을 경보로 잡습니다.
- **협력사 침해 대응:** 협력사 침해 공지가 나면 토큰 폐기·연동 해제를 바로 할 수 있게 절차를 만들어 둡니다.

## 참고 자료

- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in April 2026 (2026.5): https://cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-april-2026
- BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28): https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/
- Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13): https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
