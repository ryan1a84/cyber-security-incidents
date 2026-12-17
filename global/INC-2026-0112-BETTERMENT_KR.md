# [사고 기록] Betterment (미국)

> 한 줄 요약: 고객 연락처·생년월일 유출, 사칭 코인 사기 알림 발송. 외부 플랫폼 대상 사회공학.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0112-BETTERMENT |
| 대상 | Betterment (미국) |
| 구분 | 해외 |
| 발생일 | 1.9 |
| 공개일 | 1.12 |
| 유형 | 정보 유출 |
| 피해 | 고객 이름·연락처·생년월일 유출, 코인 사기 알림 발송 |
| 원인 | 사회공학으로 마케팅·운영용 외부 플랫폼 접근 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 로보어드바이저 Betterment가 1월 9일 사회공학 공격으로 마케팅·운영용 외부 플랫폼이 뚫려 고객 정보가 새고, 일부 고객에게 가짜 코인 투자 알림이 나갔다고 밝혔습니다 [공식]. 영향 고객 수는 공개하지 않았습니다.

## 2. 공격 기법

- 1월 9일 마케팅·운영에 쓰는 '제3자 플랫폼'을 노린 사회공학 공격으로 일부 시스템에 접근을 허용했습니다. [공식] ([TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1)](https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/))
- 공격자는 이 경로로 '1만 달러를 보내면 코인을 세 배로 불려 준다'는 사기 알림을 고객에게 보냈습니다. [보도] ([TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1)](https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/))
- 노출 정보는 이름·이메일·우편주소·전화번호·생년월일이며, 계정 접근과 로그인 정보 유출은 없다고 했습니다. [공식] ([TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1)](https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/))
- 같은 날 탐지해 접근을 끊었지만, 피해 고객 수와 구체적 수법은 밝히지 않았습니다. [보도] ([TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1)](https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/))

## 3. 재발 방지 점검 포인트

- **외부 마케팅 플랫폼 계정:** 고객 발송 권한이 있는 SaaS 계정에 피싱 방지형 MFA(FIDO2)를 적용합니다. (추정 경로 기준)
- **대량 발송 통제:** 전체 고객 대상 푸시·메일은 2인 승인과 발송 전 내용 검토를 거칩니다.
- **사칭 대응:** 공식 채널로 사기 알림 무시 안내를 바로 내보낼 절차를 준비합니다.

## 참고 자료

- TechCrunch, Fintech firm Betterment confirms data breach after hackers send fake crypto scam notification to users (2026.1): https://techcrunch.com/2026/01/12/fintech-firm-betterment-confirms-data-breach-after-hackers-send-fake-crypto-scam-notification-to-users/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
