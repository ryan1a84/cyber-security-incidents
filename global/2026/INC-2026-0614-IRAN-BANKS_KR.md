# [사고 기록] 이란 4개 은행 (멜리·테자라트·사데라트·수출개발은행, 이란)

> 한 줄 요약: 카드·모바일뱅킹 6일 넘게 장애. 4개 은행 공동 통신 인프라 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0614-IRAN-BANKS |
| 대상 | 이란 4개 은행 (멜리·테자라트·사데라트·수출개발은행, 이란) |
| 구분 | 해외 |
| 발생일 | 미상 |
| 공개일 | 6.14 |
| 유형 | 서비스 중단 |
| 피해 | 카드·모바일뱅킹 6일 넘게 장애 |
| 원인 | 4개 은행 공동 통신 인프라 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 가용성 (추정) |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 이란 4대 은행이 함께 쓰는 통신 인프라가 공격받아 카드·모바일·인터넷뱅킹이 일주일 가까이 멈췄습니다 [공식].
- 당국은 고객 정보 접근·삭제는 없었다고 밝혔습니다 [공식].
- 공동 인프라 하나가 여러 은행을 한꺼번에 멈춘 구조입니다. 국내 VAN·공동망 의존도와 비교할 만합니다 [추정].

## 2. 공격 기법

- 6월 14일 은행 조정위원회는 4개 은행이 함께 쓰는 통신 인프라가 공격받아 일부 서비스가 멈췄고 고객 정보 접근·삭제는 없었다고 밝혔습니다. [공식] ([Dawn(Reuters), Iran says limited cyberattack disrupts services at four banks, state media says (2026.6)](https://www.dawn.com/news/2007771))
- 6월 19일까지 6일 연속 모바일·인터넷뱅킹·카드 이체가 대부분 멈췄고 지점마다 줄이 섰습니다. [보도] ([intellinews, Iran's four major banks face sixth day of service hacks (2026.6)](https://www.intellinews.com/iran-s-four-major-banks-face-sixth-day-of-service-hacks-449721/))
- 'Black Wolves'라는 그룹이 텔레그램에서 자기 소행이라고 주장했지만 당국은 확인하지 않았습니다. [주장] ([intellinews, Iran's four major banks face sixth day of service hacks (2026.6)](https://www.intellinews.com/iran-s-four-major-banks-face-sixth-day-of-service-hacks-449721/))
- 이란 사이버사령부가 공격을 인정했고, 피해 확산을 막으려 카드 등 일부 서비스를 내렸습니다. [공식] ([Cyber Daily, Islamic Republic confirms banking infrastructure cyber incident (2026.6)](https://www.cyberdaily.au/security/13808-islamic-republic-confirms-banking-infrastructure-cyber-incident))
- 테헤란 식당·마트의 전자결제가 멈췄다는 주민 증언이 나왔습니다. [보도] ([Cyber Daily, Islamic Republic confirms banking infrastructure cyber incident (2026.6)](https://www.cyberdaily.au/security/13808-islamic-republic-confirms-banking-infrastructure-cyber-incident))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: Dawn(Reuters), intellinews, Cyber Daily, cm-alliance 2026년 6월 사고 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 여러 은행이 함께 쓰는 통신·결제 중계 인프라를 단일 장애점으로 보고 분리·이중화합니다.
- **비상 운영:** 공동 인프라가 멈춰도 카드 승인만은 살리는 우회 경로를 미리 훈련합니다.

## 참고 자료

- Dawn(Reuters), Iran says limited cyberattack disrupts services at four banks, state media says (2026.6.14): https://www.dawn.com/news/2007771
- intellinews, Iran's four major banks face sixth day of service hacks (2026.6.19): https://www.intellinews.com/iran-s-four-major-banks-face-sixth-day-of-service-hacks-449721/
- Cyber Daily, Islamic Republic confirms banking infrastructure cyber incident (2026.6.25): https://www.cyberdaily.au/security/13808-islamic-republic-confirms-banking-infrastructure-cyber-incident

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
