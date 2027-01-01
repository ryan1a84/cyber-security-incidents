# [사고 기록] 뉴젬스튜디오 (TBH: 태스크바 히어로)

> 한 줄 요약: SteamID64·접속 IP·기기정보, 전 계정. 외부 게임 서버 서비스 관리 도구 취약점으로 이용자 데이터 다운로드.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-NEWGEMS-TBH |
| 대상 | 뉴젬스튜디오 (TBH: 태스크바 히어로) |
| 구분 | 국내 게임 |
| 발생일 | 10.17~11.8 |
| 공개일 | 11.12 |
| 유형 | - |
| 피해 | SteamID64·접속 IP·기기정보, 전 계정 |
| 원인 | 외부 게임 서버 서비스 관리 도구 취약점으로 이용자 데이터 다운로드 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-15 |

## 1. 사건 개요

- 외부 게임 서버 서비스 관리 도구 취약점으로 이용자 데이터 다운로드
- 10.17~11.8 제3자가 이용자 데이터 다운로드, 11.9 공급사 통보 [공식]
- 게임 서버 계정 UUID·가입·접속 시각·기기 정보, 비밀번호·결제정보 제외 [공식]
- 취약점 패치·접근 차단, 공급사가 개인정보위·KISA 신고 [공식]
- 확인 못 한 점: 외부 게임 서버 서비스(BaaS) 이름은 공지·보도 모두 미공개입니다. 뒤끝 사고(11.8) 시점과 겹치지만 연결 근거는 없습니다 [추정].

## 2. 공격 기법

- 공급사는 사고 후 서버 관리자 권한과 보안 설정을 점검·강화했습니다. [공식] ([게이밍ST, タスクバーヒーローの情報漏えい (2026.11)](https://gaming-st.com/pc-games/taskbar-hero-data-breach-scam-guide/))
- 개발사는 게임 서버에 접근 가능한 개발자 계정 전체에 보안을 강화했습니다. [공식] ([4Gamers, Task Bar Hero 玩家資料外洩 (2026.11.12)](https://www.4gamers.com.tw/news/detail/83268/task-bar-hero-player-data-breach))
- 노출 항목에는 메인보드 모델·컴퓨터 이름, 계정 상태(제재·삭제)도 포함됐습니다. [공식] ([게이밍ST, タスクバーヒーローの情報漏えい (2026.11)](https://gaming-st.com/pc-games/taskbar-hero-data-breach-scam-guide/))
- 개발사는 운영자 사칭 사기에 쓰일 수 있다며 스팀 친구신청·거래 제안 주의를 당부했습니다. [공식] ([4Gamers, Task Bar Hero 玩家資料外洩 (2026.11.12)](https://www.4gamers.com.tw/news/detail/83268/task-bar-hero-player-data-breach))
- 심층 분석: [deep/INC-2026-1112-NEWGEMS-TBH_DEEP_KR.md](../../deep/2026/INC-2026-1112-NEWGEMS-TBH_DEEP_KR.md)

## 3. 재발 방지 점검 포인트

- **BaaS 관리 도구:** 공급사 관리 도구의 접근 통제와 패치 이력을 계약 때 확인합니다.
- **이용자 데이터 반출:** BaaS의 이용자 데이터 대량 다운로드를 알림으로 받습니다.
- 개발·운영·경영별 권고: [심층 분석 6장](../../deep/2026/INC-2026-1112-NEWGEMS-TBH_DEEP_KR.md#6-탐지재발-방지-권고)

## 참고 자료

- 게임메카, 스팀 방치형 게임 태스크바 히어로 개인정보 유출 (2026.11.13): https://www.gamemeca.com/en/view.php?gid=1783483
- 게이밍ST, タスクバーヒーローの情報漏えい (2026.11): https://gaming-st.com/pc-games/taskbar-hero-data-breach-scam-guide/
- 4Gamers, Task Bar Hero 玩家資料外洩 (2026.11.12): https://www.4gamers.com.tw/news/detail/83268/task-bar-hero-player-data-breach

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
