# [사고 기록] HungerRush (식당 주문·POS 플랫폼, 미국)

> 한 줄 요약: 식당 주문 플랫폼 메일 마케팅 계정이 협력사 자격증명으로 뚫려 이용객에게 협박 메일 발송.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0304-HUNGERRUSH |
| 대상 | HungerRush (식당 주문·POS 플랫폼, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.4 |
| 유형 | 정보 유출 |
| 피해 | 식당 이용객 연락처 유출, 회사 메일 주소로 협박 메일 대량 발송 |
| 원인 | 협력사 탈취 자격증명으로 이메일 마케팅 계정 접근 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 식당 1만 6천여 곳이 쓰는 주문·POS 플랫폼 HungerRush의 메일 주소로 이용객에게 협박 메일이 대량 발송됐습니다 [보도].
- 회사는 이메일 마케팅 서비스 계정 침해로 고객 연락처가 접근됐다고 밝혔습니다 [공식].

## 2. 공격 기법

- 회사는 공격자가 외부 협력사의 탈취된 자격증명으로 이메일 마케팅 서비스 계정에 들어갔다고 밝혔습니다. [공식] ([BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3)](https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/))
- 접근된 정보는 이름·이메일·우편 주소·전화번호이고, 비밀번호·SSN·카드 정보 노출 주장은 부인했습니다. [공식] ([BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3)](https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/))
- 첫 협박 메일은 support@ 주소로, 3시간 뒤 두 번째 메일이 다른 회사 주소로 발송됐습니다. [보도] ([BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3)](https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/))
- 2025년 10월 직원 PC 인포스틸러 감염과는 관련이 없다고 회사는 밝혔습니다. [공식] ([BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3)](https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/))

## 3. 재발 방지 점검 포인트

- **마케팅 SaaS 계정:** 협력사가 쓰는 메일 발송 계정에도 MFA를 걸고 공유 계정을 없앱니다.
- **대량 발송 감시:** 평소와 다른 수신자 수·발신 주소의 발송을 경보로 올립니다.
- **피해 줄이기:** 메일 도구에는 연락처만 두고 다른 고객 정보는 넣지 않습니다.

## 참고 자료

- BleepingComputer, Hacker mass-mails HungerRush extortion emails to restaurant patrons (2026.3.4): https://www.bleepingcomputer.com/news/security/hacker-mass-mails-hungerrush-extortion-emails-to-restaurant-patrons/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
