# [사고 기록] Fenris Creations (EVE Online, 아이슬란드)

> 한 줄 요약: 대부분 계정 이메일·캐릭터명, 일부 실명·생년월일. 웹사이트에 노출된 로그인 서비스 내부 자격증명 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1211-FENRIS-EVE-ONLINE |
| 대상 | Fenris Creations (EVE Online, 아이슬란드) |
| 구분 | 해외 게임사 |
| 발생일 | 12.5 |
| 공개일 | 12.11 |
| 유형 | 정보 유출 |
| 피해 | 대부분 계정 이메일·캐릭터명, 일부 실명·생년월일 |
| 원인 | 웹사이트에 노출된 로그인 서비스 내부 자격증명 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- EVE Online 개발사 Fenris Creations(옛 CCP Games)가 12월 11일 공지로 플레이어 계정 정보가 대량 수집됐다고 밝혔습니다 [공식].
- 비밀번호·결제 정보는 빠졌지만 캐릭터끼리, 캐릭터와 계정·이메일, 일부는 실명까지 이어 붙일 수 있는 데이터입니다 [공식]. 회사가 '대부분 계정'이라고 밝혀 피해 규모는 큼으로 분류했습니다.

## 2. 공격 기법

- 12월 5일(토) 제3자가 자사 웹사이트 한 곳에서 로그인 서비스용 내부 자격증명을 손에 넣었습니다. [공식] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))
- 이 자격증명으로 계정 정보를 대량 수집했습니다. 대부분 계정은 이메일·계정명·캐릭터명, 2019년 6월 이전 생성 계정 위주로 일부는 실명·생년월일까지 나갔습니다. [공식] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))
- 12월 9일 탐지해 같은 날 취약점을 막고 자격증명을 교체했으며, 관련 계정·IP를 차단했습니다. [공식] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))
- 자격증명이 웹사이트에 어떤 형태로 노출됐는지는 밝히지 않았고, 계정 탈취 흔적은 없다고 했습니다. [공식] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))
- 아이슬란드 개인정보보호청 신고 절차를 시작했고, EVE Vanguard 계정도 영향 범위에 들 수 있다고 했습니다. [공식] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))

## 3. 재발 방지 점검 포인트

- **웹 노출 자격증명:** 웹사이트 정적 파일·설정에 내부 서비스용 자격증명이 남지 않도록 배포 전 비밀값 스캔(secret scanning)을 돌립니다.
- **로그인 서비스 API:** 내부 자격증명이라도 계정 조회 API는 호출량·조회 범위를 제한하고 대량 조회를 탐지합니다.
- **캐릭터-계정 연결:** 캐릭터·계정·실명 연결 정보는 분리 저장하고, 오래된 계정의 실명·생년월일은 보존 기한을 정해 지웁니다.

## 참고 자료

- EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12.11): https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
