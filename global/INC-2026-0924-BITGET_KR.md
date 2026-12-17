# [사고 기록] Bitget 암호화폐 거래소 (아시아)

> 한 줄 요약: 쓰던 보안 제품의 제로데이로 내부 관리 시스템에 들어가 가짜 출금 명령 주입. 약 3.88억 달러 탈취, 북한 소행 의심.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0924-BITGET |
| 대상 | Bitget 암호화폐 거래소 (아시아) |
| 구분 | 해외 |
| 발생일 | 9.24 |
| 공개일 | 9.24 |
| 유형 | 금전 탈취 |
| 피해 | 핫·웜월렛에서 약 3억 8,800만 달러 탈취 |
| 원인 | 서드파티 보안 제품 제로데이로 출금 명령 위조 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Bitget은 대형 암호화폐 거래소입니다. 9월 24일 핫·웜월렛에서 무단 전송이 일어났고, CEO가 9월 28일 공격 경위를 공개했습니다 [공식]. 고객 잔고는 영향이 없고 보호기금으로 손실을 메운다고 했습니다 [공식].

## 2. 공격 기법

- 공격자는 Bitget이 쓰던 서드파티 보안 제품의 결함(CEO는 제로데이라고 설명, 제품명 비공개)으로 내부 관리 시스템에 접근했습니다. [공식] ([The Hacker News, Bitget says attacker exploited third-party security product (2026.9)](https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html))
- 이 접근으로 지갑 백엔드 서비스에 가짜 출금 명령을 넣었고, 정상 자격증명을 써 일상 관리 작업처럼 위장해 위험 통제를 우회했습니다. [공식] ([The Hacker News, Bitget says attacker exploited third-party security product (2026.9)](https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html))
- 9월 24일 18:31(UTC) 위험 통제 기준 아래 소액 테스트 전송 2건이 경보 없이 나갔고, 약 30분 뒤 대량 전송이 실행됐습니다. [공식] ([The Hacker News, Bitget says attacker exploited third-party security product (2026.9)](https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html))
- 개인 키 유출은 없었고 콜드월렛은 무사했으며, 탈취액은 약 3억 8,800만 달러입니다. [공식] ([Kaseya, The week in breach news 09/30/26 (2026.9)](https://www.kaseya.com/blog/the-week-in-breach-news-09-30-26/))
- 회사는 북한 해커를 의심했고, TRM Labs는 TraderTraitor 관련 지갑과 겹친다고 봤지만 확정하지 않았습니다. [보도] ([The Hacker News, Bitget says attacker exploited third-party security product (2026.9)](https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html))

## 3. 재발 방지 점검 포인트

- **출금 경로:** 백엔드에서 들어온 출금 명령도 지갑 시스템이 서명·다중 승인을 다시 확인한 뒤에만 실행합니다.
- **보안 제품 자체:** 내부 관리망에 붙는 보안 제품도 공격 표면으로 보고 관리 인터페이스 접근을 따로 묶습니다.
- **임계치 쪼개기:** 기준 바로 아래 소액 테스트 뒤 대량 출금이 이어지는 패턴을 묶어서 막습니다.

## 참고 자료

- The Hacker News, Bitget says attacker exploited third-party security product (2026.9.28): https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html
- Kaseya, The week in breach news 09/30/26 (2026.9.30): https://www.kaseya.com/blog/the-week-in-breach-news-09-30-26/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
