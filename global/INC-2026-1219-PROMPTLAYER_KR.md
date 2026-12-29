# [사고 기록] PromptLayer (AI 프롬프트 관리 플랫폼, 미국)

> 한 줄 요약: 고객이 맡긴 AI 업체 API 키 탈취, 계정·작업공간 정보 열람, 서비스 영구 종료. 사용자 지정 AI 업체 연동 기능 취약점, 탈취된 GitHub 토큰으로 권한 상승.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1219-PROMPTLAYER |
| 대상 | PromptLayer (AI 프롬프트 관리 플랫폼, 미국) |
| 구분 | 해외 |
| 발생일 | 12.18 |
| 공개일 | 12.19 |
| 유형 | 정보 유출 |
| 피해 | 고객이 맡긴 AI 업체 API 키 탈취, 계정·작업공간 정보 열람, 서비스 영구 종료 |
| 원인 | 사용자 지정 AI 업체 연동 기능 취약점, 탈취된 GitHub 토큰으로 권한 상승 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 12.18~12.19: 고객이 저장해 둔 외부 AI 업체 API 키가 탈취됐습니다. [공식]
- 12.19 키 교체, 12.20 모든 키 즉시 폐기를 안내했습니다. 12.22 사고 보고서를 내고 대시보드와 API를 영구 종료한다고 밝혔습니다. [공식]
- 피해 고객 수는 나오지 않았습니다. [보도]

## 2. 공격 기법

- 처음 들어온 곳은 사용자 지정 AI 업체 연동 기능의 취약점으로 추정됩니다. 서비스 계정 권한이 지나치게 넓어 운영 비밀값까지 닿았습니다. [보도] ([The Hacker News, ThreatsDay 주간 정리(PromptLayer 항목) (2026.12.24)](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html))
- 12.19 탈취된 GitHub 토큰으로 인프라 권한을 높이고 운영 DB 사본을 만들었습니다. [보도] ([The Hacker News, ThreatsDay 주간 정리(PromptLayer 항목) (2026.12.24)](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html))
- 찾아본 곳: PromptLayer 홈페이지 안내, The Hacker News, RuntimeWire. 사고 보고서 전문은 읽지 못함.

## 3. 재발 방지 점검 포인트

- **이용 고객:** PromptLayer에 한 번이라도 저장한 API 키는 각 AI 업체에서 직접 폐기하고 사용량과 요금을 확인합니다.
- **중간 서비스:** 사용량 한도와 접속 위치 제한을 건 전용 키만 맡깁니다.

## 참고 자료

- PromptLayer, 보안 사고 안내 (2026.12.22): https://www.promptlayer.com/
- The Hacker News, ThreatsDay 주간 정리(PromptLayer 항목) (2026.12.24): https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html
- RuntimeWire, PromptLayer 대시보드·API 중단 (2026.12.20): https://runtimewire.com/article/promptlayer-security-incident-api-outage-key-rotation

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
