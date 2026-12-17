# [사고 기록] Rockstar Games (미국)

> 한 줄 요약: 사내 분석 데이터 유출·협박. 분석 SaaS(Anodot) 토큰 탈취로 Snowflake 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0411-ROCKSTAR-GAMES |
| 대상 | Rockstar Games (미국) |
| 구분 | 해외 게임사 |
| 발생일 | - |
| 공개일 | 4.11 |
| 유형 | 정보 유출 |
| 피해 | 사내 분석 데이터 유출, 공개 협박 |
| 원인 | 분석 SaaS(Anodot) 토큰 탈취로 Snowflake 접근 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 외부 분석 도구(Anodot)가 먼저 뚫리고, 거기 저장된 토큰으로 Rockstar의 Snowflake 데이터 웨어하우스가 털렸습니다 [보도]. 회사는 '비중요 회사 정보' 일부만 접근당했고 플레이어 영향은 없다고 밝혔습니다 [공식]. 같은 경로로 Vimeo 등 여러 회사가 피해를 봤습니다(INC-2026-0407-ANODOT-SAAS).

## 2. 공격 기법

- ShinyHunters가 클라우드 분석·이상탐지 도구 Anodot을 뚫고 여기 저장된 인증 토큰을 빼냈습니다. [보도] ([Tom's Hardware, Rockstar Games confirms it was hacked by malicious group — 'ShinyHunters' takes credit (2026.4.11)](https://www.tomshardware.com/tech-industry/cyber-security/rockstar-games-confirms-it-was-hacked-by-malicious-group-shinyhunters-takes-credit-gives-until-april-14-to-pay-ransom-or-risk-leaking-confidential-data-shinyhunters))
- 이 토큰으로 정상 내부 사용자처럼 Rockstar의 Snowflake 계정에 접속했고, Snowflake 자체 보안을 뚫은 것은 아닙니다. [보도] ([Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13)](https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again))
- Rockstar는 '제한된 양의 비중요 회사 정보'에 접근당했고 회사·플레이어 영향은 없다고 밝혔습니다. [공식] ([Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13)](https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again))
- 공격 그룹은 4월 14일까지 돈을 내지 않으면 공개하겠다고 협박했고, 이후 7,860만 건 이상을 빼냈다고 주장했습니다. [주장] ([BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28)](https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/))

## 3. 재발 방지 점검 포인트

- **분석 SaaS 연동:** 외부 분석 도구에 준 데이터 웨어하우스 토큰을 읽기 전용·최소 범위로 줄이고 주기적으로 바꿉니다.
- **데이터 웨어하우스:** 연동 계정의 대량 조회·새 IP 접속을 탐지하고, 협력사 침해 공지가 나면 토큰을 바로 폐기합니다.

## 참고 자료

- Tom's Hardware, Rockstar Games confirms it was hacked by malicious group — 'ShinyHunters' takes credit (2026.4.11): https://www.tomshardware.com/tech-industry/cyber-security/rockstar-games-confirms-it-was-hacked-by-malicious-group-shinyhunters-takes-credit-gives-until-april-14-to-pay-ransom-or-risk-leaking-confidential-data-shinyhunters
- Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13): https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again
- BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28): https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
