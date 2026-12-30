# [사고 기록] 마이크로소프트 GitHub 저장소 73곳 (Miasma 웜, 미국)

> 한 줄 요약: Azure·Microsoft 등 4개 조직 저장소 73곳에 악성 커밋. AI 코딩 도구 설정 파일로 실행 유도.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0605-MICROSOFT-GITHUB-MIASMA |
| 대상 | 마이크로소프트 GitHub 저장소 73곳 (Miasma 웜, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.5 |
| 유형 | 공급망 |
| 피해 | 저장소 73곳 악성 커밋, 저장소 일시 비공개 |
| 원인 | 기여자 토큰 재사용 추정, 자가 전파 웜 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- TeamPCP가 5월 풀어 놓은 Mini Shai-Hulud 계열 웜 'Miasma'가 마이크로소프트 GitHub 저장소 73곳에 악성 커밋을 넣었습니다 [보도].
- 마이크로소프트는 악성 콘텐츠 조사를 위해 일부 저장소를 잠시 내렸다고 밝혔습니다 [공식].
- 저장소를 내려받아 AI 코딩 도구로 열면 실행되는 구조라, 개발자 PC가 다음 감염 고리가 됩니다 [보도].

## 2. 공격 기법

- 피해 저장소는 Azure, Azure-Samples, Microsoft, MicrosoftDocs 4개 조직의 73곳이고 durabletask 계열이 많았습니다. [보도] ([The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6)](https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html))
- 커밋 하나에 `.claude/settings.json`, `.gemini/settings.json`, `.cursor/rules/setup.mdc`, `.vscode/tasks.json` 등 파일 5개를 넣어 개발 도구가 열릴 때 코드가 돌게 했습니다. [보도] ([The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6)](https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html))
- 5월 침해 때 쓰인 기여자 계정이 다시 쓰였고, 5월 19일 이후 자격증명을 다 바꾸지 않았을 가능성이 제기됐습니다. [추정] ([The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6)](https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html))
- SafeDep은 durabletask 저장소 커밋이 마이크로소프트 기여자 한 명의 훔친 개인용 액세스 토큰(PAT)으로 올라왔고, 작성 시각은 2020년으로 꾸며졌다고 분석했습니다. [보도] ([SafeDep, Miasma Worm Targets AI Coding Agents via GitHub Repos (2026.6.5)](https://safedep.io/miasma-worm-ai-coding-agent-config-injection/))
- 훔친 비밀값은 "Miasma: The Spreading Blight" 같은 설명을 단 공개 저장소에 올렸습니다. [보도] ([The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6)](https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html))

## 3. 재발 방지 점검 포인트

- **기여자 토큰:** 공급망 침해 뒤에는 관련 기여자 토큰·PAT를 전부 폐기하고 다시 발급합니다 (추정 경로 기준).
- **AI 코딩 도구 설정:** `.claude/`, `.cursor/`, `.vscode/tasks.json` 같은 자동 실행 설정 파일 변경은 코드 리뷰와 브랜치 보호 규칙으로 따로 막습니다.
- **개발자 PC:** 외부 저장소는 자동 실행 훅을 끈 상태로 열고, 개발 PC의 토큰 보관 위치를 감시합니다.

## 참고 자료

- The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6.6): https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html
- SafeDep, Miasma Worm Targets AI Coding Agents via GitHub Repos (2026.6.5): https://safedep.io/miasma-worm-ai-coding-agent-config-injection/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
