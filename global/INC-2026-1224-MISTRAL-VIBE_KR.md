# [사고 기록] 미스트랄 AI (AI 코딩·업무 도구 Vibe, 프랑스)

> 한 줄 요약: 고객 소스코드·업로드 파일·대화 기록과 그 안의 키 노출 가능성, 고객 수 미공개. 클라우드 샌드박스 무단 접근, 시스템 자격증명 탈취, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-MISTRAL-VIBE |
| 대상 | 미스트랄 AI (AI 코딩·업무 도구 Vibe, 프랑스) |
| 구분 | 해외 |
| 발생일 | 11월 초 |
| 공개일 | 12.24 |
| 유형 | 무단 접근 |
| 피해 | 고객 소스코드·업로드 파일·대화 기록과 그 안의 키 노출 가능성, 고객 수 미공개 |
| 원인 | 클라우드 샌드박스 무단 접근, 시스템 자격증명 탈취, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 11월 초: Vibe의 클라우드 작업 공간(샌드박스) 일부에 외부인이 들어왔습니다. 11.3~11.4에 만들어져 공격 때 켜져 있던 것만 해당합니다. [보도]
- 회사는 몇 시간 안에 막고 탈취된 시스템 자격증명을 폐기했으며 해당 샌드박스를 없앴다고 밝혔습니다. [보도]
- 12.24: 공격 50여 일 뒤 고객에게 알렸고 12.27 언론에 확인했습니다. 무엇이 복사됐는지는 정확히 확인할 수 없다고 했습니다. [보도]
- 5월 TanStack 공급망 공격 피해(INC-2026-0511-TANSTACK-SUPPLY-CHAIN)와는 별건입니다. [보도]

## 2. 공격 기법

- 침투 방법은 미공개입니다. 샌드박스 취약점인지 내부 자격증명 탈취인지도 밝히지 않았습니다. [보도] ([TechRadar, 미스트랄 Vibe 샌드박스 보안 사고 (2026.12.28)](https://www.techradar.com/pro/security/we-cannot-confirm-precisely-what-data-was-present-mistral-reveals-security-incident-hit-ai-vibe-sandboxes))
- 코딩용 샌드박스에는 저장소를 복제하고 커밋을 올릴 수 있는 GitHub 토큰이 들어 있습니다. 토큰이 악용된 증거는 보도되지 않았습니다. [보도] ([The Hacker News, 미스트랄 AI Vibe 샌드박스 침입 (2026.12.28)](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html))
- 찾아본 곳: SecurityWeek, The Hacker News, TechRadar, SC World. 회사 보안 권고 목록에는 이 사고가 없음(12.28 기준).

## 3. 재발 방지 점검 포인트

- **Vibe 이용 고객:** 11.3~11.4 작업에 쓴 GitHub 토큰·API 키·클라우드 키를 새로 발급하고, 11.4 이후 사용 기록을 확인합니다.
- **AI 코딩 도구:** 저장소 권한은 작업에 필요한 곳만 주고, 샌드박스에는 수명이 짧은 키만 넣습니다.

## 참고 자료

- SecurityWeek, 미스트랄 AI Vibe 이용자 침해 공개 (2026.12.28): https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/
- The Hacker News, 미스트랄 AI Vibe 샌드박스 침입 (2026.12.28): https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html
- TechRadar, 미스트랄 Vibe 샌드박스 보안 사고 (2026.12.28): https://www.techradar.com/pro/security/we-cannot-confirm-precisely-what-data-was-present-mistral-reveals-security-incident-hit-ai-vibe-sandboxes

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
