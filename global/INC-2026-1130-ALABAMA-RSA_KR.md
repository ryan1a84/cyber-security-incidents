# [사고 기록] 앨라배마 퇴직연금 RSA (회원 온라인 서비스, 미국)

> 한 줄 요약: 최소 4명 정보 열람 추정, 온라인 서비스 이틀간 중단. 다른 곳에서 유출된 비밀번호로 크리덴셜 스터핑.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1130-ALABAMA-RSA |
| 대상 | 앨라배마 퇴직연금 RSA (회원 온라인 서비스, 미국) |
| 구분 | 해외 |
| 발생일 | 11.30 |
| 공개일 | 11.30 |
| 유형 | 계정 탈취 |
| 피해 | 최소 4명 정보 열람 추정, 온라인 서비스 이틀간 중단 |
| 원인 | 다른 곳에서 유출된 비밀번호로 크리덴셜 스터핑 |
| 피해 규모 | 작음 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 11.30(월) 아침 공격을 받아 사이트를 닫았고 12.1 오후 다시 열었습니다. [보도]
- 주 공무원 등 약 40만 명의 연금을 맡은 기관입니다. 사이트에서 돈을 옮길 수는 없다고 했습니다. [보도]

## 2. 공격 기법

- AI를 활용한 크리덴셜 스터핑이었습니다. 다른 사이트에서 나온 아이디·비밀번호를 대입했습니다. [보도] ([Alabama Reporter, Alabama retirement board gives website cyberattack update (2026.12.10)](https://www.alreporter.com/2026/12/10/alabama-retirement-board-reviews-pension-gains-gives-website-cyberattack-update))
- 찾아본 곳: Alabama Reporter, The Record.

## 3. 재발 방지 점검 포인트

- **회원 로그인:** MFA를 기본으로 켜고, 이미 유출된 비밀번호는 쓰지 못하게 합니다.
- **로그인 시도 묶음 탐지:** IP가 달라도 실패가 몰리면 추가 확인을 요구합니다.

## 참고 자료

- Alabama Reporter, Alabama retirement board gives website cyberattack update (2026.12.10): https://www.alreporter.com/2026/12/10/alabama-retirement-board-reviews-pension-gains-gives-website-cyberattack-update
- The Record, Government systems in Illinois, Alabama taken down after cybersecurity incidents (2026.12.01): https://therecord.media/cyberattacks-at-cook-county-circuit-court-alabama-pension-site

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
