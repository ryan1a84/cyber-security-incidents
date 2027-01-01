# [사고 기록] Flickr (미국)

> 한 줄 요약: 회원 이름·이메일·IP·활동 정보 노출 가능성. 이메일 발송 위탁사 시스템 취약점.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0206-FLICKR |
| 대상 | Flickr (미국) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 2.6 |
| 유형 | 정보 유출 |
| 피해 | 회원 이름·이메일·IP·활동 정보 노출 가능성 |
| 원인 | 이메일 발송 위탁사 시스템 취약점 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 사진 공유 서비스 Flickr가 이메일 서비스 위탁사 시스템의 취약점으로 회원 정보가 노출됐을 수 있다고 알렸습니다 [공식]. 비밀번호·카드번호는 해당이 없고, 영향받은 회원 수는 밝히지 않았습니다 [공식].

## 2. 공격 기법

- 2월 5일 이메일 서비스 위탁사가 운영하는 시스템의 취약점을 통보받고 몇 시간 안에 해당 시스템 접근을 막았습니다. [공식] ([BleepingComputer, Flickr discloses potential data breach exposing users' names, emails (2026.2)](https://www.bleepingcomputer.com/news/security/flickr-discloses-potential-data-breach-exposing-users-names-emails/))
- 위탁사 이름과 취약점 내용은 밝히지 않았습니다. 노출 가능 항목은 이름·이메일·사용자명·계정 유형·IP·대략적 위치·활동 기록입니다. [공식] ([BleepingComputer, Flickr discloses potential data breach exposing users' names, emails (2026.2)](https://www.bleepingcomputer.com/news/security/flickr-discloses-potential-data-breach-exposing-users-names-emails/))
- 위탁사 감시를 늘리고 시스템 구조를 보강하겠다고 했고, 이용자에게는 피싱 메일 주의와 재사용 비밀번호 변경을 권했습니다. [공식] ([BleepingComputer, Flickr discloses potential data breach exposing users' names, emails (2026.2)](https://www.bleepingcomputer.com/news/security/flickr-discloses-potential-data-breach-exposing-users-names-emails/))

## 3. 재발 방지 점검 포인트

- **메일 위탁사:** 발송 업체에 넘기는 회원 필드를 발송에 필요한 최소한으로 줄입니다.
- **위탁사 점검:** 회원 정보를 받는 외부 업체의 취약점 통보·차단 절차를 계약에 넣고 정기 점검합니다.

## 참고 자료

- BleepingComputer, Flickr discloses potential data breach exposing users' names, emails (2026.2): https://www.bleepingcomputer.com/news/security/flickr-discloses-potential-data-breach-exposing-users-names-emails/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
