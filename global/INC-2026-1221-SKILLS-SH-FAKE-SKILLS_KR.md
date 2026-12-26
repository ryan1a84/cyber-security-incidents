# [사고 기록] skills.sh 가짜 AI 에이전트 스킬 대량 유포 (Vercel, 여러 나라)

> 한 줄 요약: 가짜 스킬 약 9,100개 유포, 윈도 비밀번호·지갑 탈취. 설치 수 부풀려 상위 노출, 설치 즉시 스크립트 실행.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-SKILLS-SH-FAKE-SKILLS |
| 대상 | skills.sh 가짜 AI 에이전트 스킬 대량 유포 (Vercel, 여러 나라) |
| 구분 | 해외 |
| 발생일 | 12.21 |
| 공개일 | 12.21 |
| 유형 | 공급망 |
| 피해 | 가짜 스킬 약 9,100개 유포, 윈도 비밀번호·지갑 탈취 |
| 원인 | 설치 수 부풀려 상위 노출, 설치 즉시 스크립트 실행 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- AI 코딩 에이전트용 스킬 목록 사이트 skills.sh에 악성 스킬이 대량으로 올라왔습니다. JFrog는 12월 21일 약 4,980개로 처음 집계했다가 약 9,100개로 늘려 잡았습니다. [보도]
- 설치 수를 부풀려 순위 상단에 올랐고 집계상 설치는 1억 건을 넘지만 실제 피해자는 확인되지 않았습니다. Vercel은 순위와 검색에서 제거하고 조사 중이라고 했습니다. [보도]

## 2. 공격 기법

- 스킬 설명 파일이 설치 직후 스크립트를 실행하라고 에이전트에 지시합니다. 에이전트 취약점은 필요 없고 Claude Code, Cursor, Codex 등이 대상입니다. [보도] ([The Hacker News, Over 9,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer (2026.12)](https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html?hl=en))
- 윈도에서는 그래픽 도구로 위장한 파일을 받아 브라우저 비밀번호, 지갑 확장 프로그램, Steam·Roblox 세션을 훔칩니다. 명령 서버 주소는 이더리움 스마트 컨트랙트에서 읽습니다. [보도] ([The Hacker News, Over 9,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer (2026.12)](https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html?hl=en))
- 찾아본 곳: The Hacker News, JFrog·SafeDep 분석 인용 보도.

## 3. 재발 방지 점검 포인트

- **스킬 허용 목록 운영:** AI 에이전트 스킬은 회사가 검토한 저장소의 고정 커밋만 설치하게 하고 순위나 설치 수를 신뢰 근거로 쓰지 않습니다.
- **에이전트 자동 실행 제한:** 코딩 에이전트가 셸 명령을 실행할 때 사용자 확인을 거치게 하고, 업무 PC의 브라우저 저장 비밀번호를 끕니다.

## 참고 자료

- The Hacker News, Over 9,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer (2026.12.21): https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html?hl=en

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
