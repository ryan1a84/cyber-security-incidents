# [사고 기록] 칙필레 (Chick-fil-A, 미국)

> 한 줄 요약: 멤버십 앱 계정 13,322개 크리덴셜 스터핑. 포인트 잔액·카드 끝 4자리·QR 결제 코드 노출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0722-CHICK-FIL-A |
| 대상 | 칙필레 (Chick-fil-A, 미국) |
| 구분 | 해외 |
| 발생일 | 6.17 |
| 공개일 | 7.22 |
| 유형 | 계정 탈취 |
| 피해 | 1만 3천여 명 계정 탈취, 포인트·결제 정보 노출 |
| 원인 | 재사용 비밀번호로 크리덴셜 스터핑 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 미국 패스트푸드 체인 칙필레가 멤버십(Chick-fil-A One) 계정 13,322개가 크리덴셜 스터핑으로 털렸다고 주 법무장관에 신고했습니다 [공식].
- 6월 17~19일 웹과 모바일 앱에 자동화 로그인 공격이 들어왔고, 7월 13일 피해를 확정했습니다.
- 2023년에도 같은 수법으로 7만 1천 명이 털렸습니다. 포인트·잔액이 걸린 회원 앱은 게임 계정과 같은 공격을 받습니다 [추정].

## 2. 공격 기법

- 다른 곳에서 유출된 이메일·비밀번호 쌍으로 자동화 도구를 돌려 웹·앱에 로그인했습니다. [공식] ([BleepingComputer, Chick-fil-A discloses data breach after credential stuffing attacks (2026.07)](https://www.bleepingcomputer.com/news/security/chick-fil-a-discloses-data-breach-after-credential-stuffing-attacks/))
- 노출 항목은 이름·이메일·멤버십 번호·모바일 결제 번호·QR 코드·잔액·카드 끝 4자리이고, 저장돼 있으면 생일·주소도 포함됩니다. [공식] ([BleepingComputer, Chick-fil-A discloses data breach after credential stuffing attacks (2026.07)](https://www.bleepingcomputer.com/news/security/chick-fil-a-discloses-data-breach-after-credential-stuffing-attacks/))
- 메인 법무장관 신고 기준 13,322명입니다. [공식] ([BleepingComputer, Chick-fil-A data breach affects more than 13,000 customers (2026.07)](https://bleepingcomputer.com/news/security/chick-fil-a-data-breach-affects-more-than-13-000-customers))
- 피해 계정을 강제 로그아웃하고 결제수단을 지운 뒤 잔액을 복구했습니다. [공식] ([BleepingComputer, Chick-fil-A data breach affects more than 13,000 customers (2026.07)](https://bleepingcomputer.com/news/security/chick-fil-a-data-breach-affects-more-than-13-000-customers))

## 3. 재발 방지 점검 포인트

- **로그인 방어:** 로그인 API에 봇 탐지와 IP·기기 단위 속도 제한을 걸고, 유출 비밀번호 목록과 대조합니다.
- **결제 연결 계정:** 잔액·결제수단이 붙은 계정은 새 기기 로그인 때 추가 인증을 요구합니다.
- **이상 사용:** 짧은 시간에 여러 계정에서 잔액 사용·결제수단 변경이 몰리면 바로 막습니다.

## 참고 자료

- BleepingComputer, Chick-fil-A 크리덴셜 스터핑 유출 공개 (2026.7.22): https://www.bleepingcomputer.com/news/security/chick-fil-a-discloses-data-breach-after-credential-stuffing-attacks/
- BleepingComputer, Chick-fil-A 1만 3천여 명 피해 (2026.7.24): https://bleepingcomputer.com/news/security/chick-fil-a-data-breach-affects-more-than-13-000-customers

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
