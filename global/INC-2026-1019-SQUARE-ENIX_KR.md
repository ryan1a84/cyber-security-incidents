# [사고 기록] 스퀘어 에닉스 (일본)

> 한 줄 요약: 일부 계정 불법 로그인. 크리덴셜 스터핑.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1019-SQUARE-ENIX |
| 대상 | 스퀘어 에닉스 (일본) |
| 구분 | 해외 게임사 |
| 발생일 | 10.19 |
| 공개일 | 10.19 |
| 유형 | - |
| 피해 | 일부 계정 불법 로그인 |
| 원인 | 크리덴셜 스터핑 |
| 피해 규모 | - |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 계정 공격: 스퀘어 에닉스는 크리덴셜 스터핑 [보도], Jagex는 인증 토큰 정보까지 접근당할 가능성이 있어 전 계정의 인증 토큰을 초기화했습니다 [공식].

## 2. 공격 기법

- 공격 대상은 「파이널 판타지 14」에 쓰는 스퀘어 에닉스 계정 [공식] ([GameBusiness.jp, FF14 스퀘어 에닉스 '부정 접근과 계정 관리 주의' 게재 (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))
- 타사 서비스에서 유출된 이메일(또는 계정 ID)·비밀번호 조합으로 로그인 시도 [공식] ([GameBusiness.jp, FF14 스퀘어 에닉스 '부정 접근과 계정 관리 주의' 게재 (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))
- 회사는 자사 보안·DB가 직접 뚫린 것은 아니라고 밝힘 [공식] ([Kotaku, Capcom and Square Enix Suffer Online Attacks As Hackers Access Player Data (2026.10.23)](https://kotaku.com/capcom-and-square-enix-suffer-online-attacks-as-hackers-access-player-data-2000749070))
- 탈취 의심 계정은 로그인을 제한하고 해제 안내를 등록 메일로 보냄 [공식] ([GameBusiness.jp, FF14 스퀘어 에닉스 '부정 접근과 계정 관리 주의' 게재 (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))
- 부정 접근이 늘면 전 계정 비밀번호 일괄 초기화도 검토한다고 밝힘 [공식] ([GameBusiness.jp, FF14 스퀘어 에닉스 '부정 접근과 계정 관리 주의' 게재 (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))
- 키로거 대비책으로 일회용 비밀번호(OTP) 소프트웨어 토큰 사용을 권고 [공식] ([GameBusiness.jp, FF14 스퀘어 에닉스 '부정 접근과 계정 관리 주의' 게재 (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))

## 3. 재발 방지 점검 포인트

- **로그인 시도:** 유출 계정 대입(크리덴셜 스터핑)을 IP·기기 단위로 제한합니다.
- **게임 계정:** 새 기기 로그인에 2단계 인증을 적용합니다.

## 참고 자료

- GameBusiness.jp, FF14 스퀘어 에닉스 '부정 접근과 계정 관리 주의' 게재 (2026.10.19): https://gamebusiness.jp/article/2026/10/19/28372.html
- Kotaku, Capcom and Square Enix Suffer Online Attacks As Hackers Access Player Data (2026.10.23): https://kotaku.com/capcom-and-square-enix-suffer-online-attacks-as-hackers-access-player-data-2000749070

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
