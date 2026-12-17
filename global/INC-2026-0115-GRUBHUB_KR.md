# [사고 기록] Grubhub (미국)

> 한 줄 요약: 고객 상담(Zendesk) 데이터 탈취 확인. Drift 사고 때 유출된 비밀값 재사용 보도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0115-GRUBHUB |
| 대상 | Grubhub (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.15 |
| 유형 | 정보 유출 |
| 피해 | Zendesk 상담·옛 Salesforce 데이터 탈취(보도) |
| 원인 | Salesloft Drift 사고 때 털린 비밀·자격증명 재사용(보도) |
| 피해 규모 | 작음 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 음식 배달 플랫폼 Grubhub가 외부인이 일부 시스템에서 데이터를 내려받았다고 1월 15일 확인했습니다 [공식]. 2025년 Salesloft Drift 사고 때 털린 비밀값·자격증명이 쓰였고 ShinyHunters가 금전을 요구하고 있다는 보도가 나왔습니다 [보도].

## 2. 공격 기법

- 회사는 '권한 없는 자가 최근 일부 Grubhub 시스템에서 데이터를 내려받았다'며, 금융정보·주문 내역은 영향이 없다고 밝혔습니다. [공식] ([BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1)](https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/))
- 탈취 데이터는 고객 지원 채팅(Zendesk)의 최근 데이터와 2025년 2월 침해 때의 옛 Salesforce 데이터라고 소식통들이 전했습니다. [보도] ([BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1)](https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/))
- 침입에는 2025년 8월 Salesloft Drift OAuth 토큰 탈취 사고에서 빼낸 비밀값·자격증명이 쓰였다고 보도됐습니다. [보도] ([BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1)](https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/))
- ShinyHunters가 비트코인을 요구하며 데이터 공개를 막는 대가를 흥정하고 있다는 보도가 있지만, 회사는 확인하지 않았습니다. [보도] ([BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1)](https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/))
- 침해 시점과 고객 데이터 포함 여부는 공개되지 않았습니다. [보도] ([Security Magazine, Grubhub data stolen in confirmed hack, questions remain (2026.1)](https://www.securitymagazine.com/articles/102081-grubhub-data-stolen-in-confirmed-hack-questions-remain))

## 3. 재발 방지 점검 포인트

- **연동 토큰·비밀값:** 외부 SaaS 연동 사고가 나면 영향받은 OAuth 토큰·API 키·비밀번호를 한꺼번에 폐기·재발급합니다. (추정 경로 기준)
- **상담 시스템:** Zendesk 같은 상담 도구의 API 접근을 IP·범위로 제한하고 대량 내보내기에 경보를 겁니다. (추정 경로 기준)
- **데이터 보관:** 상담 기록의 보관 기간을 정해 오래된 데이터를 지웁니다.

## 참고 자료

- BleepingComputer, Grubhub confirms hackers stole data in recent security breach (2026.1): https://www.bleepingcomputer.com/news/security/grubhub-confirms-hackers-stole-data-in-recent-security-breach/
- Security Magazine, Grubhub data stolen in confirmed hack, questions remain (2026.1): https://www.securitymagazine.com/articles/102081-grubhub-data-stolen-in-confirmed-hack-questions-remain

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
