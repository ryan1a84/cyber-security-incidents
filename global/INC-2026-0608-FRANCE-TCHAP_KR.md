# [사고 기록] 정부 메신저 Tchap (프랑스)

> 한 줄 요약: 공무원 7만3,467명 이름·메일·소속 노출. 탈취 계정 하나로 공개 대화방 수집.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0608-FRANCE-TCHAP |
| 대상 | 정부 메신저 Tchap (프랑스) |
| 구분 | 해외 |
| 발생일 | 6.7 |
| 공개일 | 6.8 |
| 유형 | 정보 유출 |
| 피해 | 공무원 7만3,467명 이름·메일·소속 노출 |
| 원인 | 탈취 계정으로 공개 대화방 자료 수집 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 프랑스 공무원 업무 메신저 Tchap에서 탈취 계정 하나로 공개 대화방 정보가 대량 수집됐습니다 [공식].
- 운영 기관 DINUM이 공개했고 개인정보 감독기관 CNIL에 신고했습니다.
- 비공개 대화는 암호화로 지켜졌지만, 암호화하지 않은 공개방이 그대로 열려 있었습니다 [공식].

## 2. 공격 기법

- 6월 8일 DINUM이 공개했고, 국가사이버보안청(ANSSI)이 전날 침해를 탐지했습니다. [공식] ([BleepingComputer, French govt messaging service breached in account hijacking attack (2026.6)](https://bleepingcomputer.com/news/security/french-govt-messaging-service-breached-in-account-hijacking-attack))
- 공격자는 탈취된 사용자 계정으로 접근했고, DINUM은 이 계정을 찾아 막아 지속 접근을 끊었습니다. [공식] ([BleepingComputer, French govt says Tchap breach affected over 73,000 accounts (2026.6)](https://bleepingcomputer.com/news/security/french-govt-says-tchap-breach-affected-over-73-000-accounts))
- 암호화하지 않는 공개 대화방에서 이름·메일·소속 기관·아바타가 수집됐습니다. [공식] ([BleepingComputer, French govt says Tchap breach affected over 73,000 accounts (2026.6)](https://bleepingcomputer.com/news/security/french-govt-says-tchap-breach-affected-over-73-000-accounts))
- 등록자 82만5천여 명 가운데 7만3,467명(9% 미만)이 영향을 받았습니다. [공식] ([BleepingComputer, French govt says Tchap breach affected over 73,000 accounts (2026.6)](https://bleepingcomputer.com/news/security/french-govt-says-tchap-breach-affected-over-73-000-accounts))
- 공격자는 교육 부문 계정을 사회공학으로 얻었고, 세무 당국 PowerShell 스크립트에 하드코딩된 LDAP 자격증명도 손에 넣었다고 주장했습니다. [주장] ([BleepingComputer, French govt messaging service breached in account hijacking attack (2026.6)](https://bleepingcomputer.com/news/security/french-govt-messaging-service-breached-in-account-hijacking-attack))
- 메시지 약 65만 건과 문서·미디어 13.5GB를 가져갔다는 주장은 확인되지 않았습니다. [주장] ([BleepingComputer, French govt messaging service breached in account hijacking attack (2026.6)](https://bleepingcomputer.com/news/security/french-govt-messaging-service-breached-in-account-hijacking-attack))

## 3. 재발 방지 점검 포인트

- **계정 탈취:** 정부 메신저 로그인에 MFA와 기기 인증을 강제하고, 사회공학 계정 복구 요청은 별도 확인합니다.
- **대량 조회:** 한 계정이 여러 공개방을 짧은 시간에 훑는 요청을 탐지·차단합니다.
- **스크립트 속 자격증명:** 공유 스크립트에 박힌 LDAP 계정을 찾아 회수합니다. (추정 경로 기준)

## 참고 자료

- BleepingComputer, French govt messaging service breached in account hijacking attack (2026.6.9): https://bleepingcomputer.com/news/security/french-govt-messaging-service-breached-in-account-hijacking-attack
- BleepingComputer, French govt says Tchap breach affected over 73,000 accounts (2026.6.12): https://bleepingcomputer.com/news/security/french-govt-says-tchap-breach-affected-over-73-000-accounts

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
