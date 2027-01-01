# [사고 기록] 항공우주·방산 기업 대상 AI 공격 캠페인 (미국·유럽)

> 한 줄 요약: 130여 곳 표적, Artifactory 138대 관리자 권한 탈취. AI 에이전트로 소프트웨어 저장소·외부 노출 서비스 공략.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-HUNTIO-AEROSPACE-AI |
| 대상 | 항공우주·방산 기업 대상 AI 공격 캠페인 (미국·유럽) |
| 구분 | 해외 |
| 발생일 | 2026.7~11 |
| 공개일 | 12.21 |
| 유형 | 침해 캠페인 |
| 피해 | 130여 곳 표적, Artifactory 138대 관리자 권한 탈취 |
| 원인 | AI 에이전트로 소프트웨어 저장소·외부 노출 서비스 공략 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 인증·인가 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 보안업체 Hunt.io가 노출된 공격자 서버 4대에서 약 3만 개 파일을 분석해, 미국·유럽의 항공우주·방산 조직 130여 곳을 노린 공격을 공개했습니다. [보도]
- 공격자는 JFrog Artifactory 서버 약 320대를 시험해 138대에서 관리자 권한을 얻었고, 유럽 항공우주 제조사 한 곳을 포함해 수십 대에서 명령 실행 기록이 나왔습니다. [보도]
- 중국어 자료가 서버 4대에서 모두 나와 중국어 사용 조직으로 보이지만, Hunt.io는 특정 그룹으로 지목하지 않았습니다. [추정]

## 2. 공격 기법

- 정찰, 취약점 공격, AI 서비스 탐색, 정보 정리를 서버별로 나눠 맡겼고, DeepSeek·Grok 모델을 쓰는 AI 에이전트가 대부분의 작업을 실행했습니다. [보도] ([SecurityWeek, AI-Assisted Campaign Targets Aerospace and Defense Firms in US, Europe (2026.12)](https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/))
- 사람은 표적 목록과 범위만 정했습니다. Artifactory 관리자 권한을 얻은 구체적인 방법은 보도에 나오지 않았습니다. [보도] ([SecurityWeek, AI-Assisted Campaign Targets Aerospace and Defense Firms in US, Europe (2026.12)](https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/))
- Artifactory 대량 점검은 7월 30~31일에 이뤄졌습니다. 320대 시험·138대 관리자 권한은 공격자 자신의 보고서에 나온 집계입니다. [보도] ([Hunt.io, Autonomous AI Agents Targeted 130+ US and European Aerospace & Defense Suppliers (2026.12.21)](https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers))
- 찾아본 곳: Hunt.io 분석 원문, SecurityWeek.

## 3. 재발 방지 점검 포인트

- **저장소 서버 인터넷 차단:** Artifactory 같은 패키지 저장소는 사내망에 두고, 기본 계정과 익명 접근을 끕니다.
- **사내 AI 서비스 점검:** 외부에서 열리는 Open WebUI 등 사내 AI 도구를 찾아 SSO 뒤로 옮깁니다.

## 참고 자료

- SecurityWeek, AI-Assisted Campaign Targets Aerospace and Defense Firms in US, Europe (2026.12.23): https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/
- Hunt.io, Autonomous AI Agents Targeted 130+ US and European Aerospace & Defense Suppliers (2026.12.21): https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
