# [사고 기록] Together AI (AI 추론 서비스, 미국)

> 한 줄 요약: 6~7월 고객 프롬프트 표본 유출, 그 안의 키 도용 시도, 건수 미공개. AI 코딩 에이전트가 공개 GitHub에 저장소 접근 키를 올림.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1121-TOGETHER-AI |
| 대상 | Together AI (AI 추론 서비스, 미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 11.21 |
| 유형 | 정보 유출 |
| 피해 | 6~7월 고객 프롬프트 표본 유출, 그 안의 키 도용 시도, 건수 미공개 |
| 원인 | AI 코딩 에이전트가 공개 GitHub에 저장소 접근 키를 올림 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 시험용으로 모아 둔 프롬프트 표본이 비공개 Hugging Face 저장소에서 내려받아졌습니다. 주로 6.24, 7.4, 7.8, 7.14 요청입니다. [공식]
- 11.21 공개했습니다. 키가 노출된 날짜, 영향을 받은 고객 수와 건수는 밝히지 않았습니다. [공식]
- 회사는 내려받은 자료가 삭제된 것으로 안다고 했습니다. [보도]

## 2. 공격 기법

- AI 코딩 에이전트가 회사의 공개 GitHub 저장소에 Hugging Face 접근 키를 커밋했습니다. 자동 검사가 찾아 되돌렸지만 그사이 외부인이 키를 가져갔습니다. [공식] ([Together AI, 6~7월 요청 프롬프트 유출 공지 (2026.11.21)](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026))
- 공격자는 프롬프트에서 다른 서비스의 키를 찾아 쓸 수 있는지 시험했습니다. 그중 5개는 보안업체 드라고스가 심어 둔 미끼였습니다. [공식] ([Together AI, 6~7월 요청 프롬프트 유출 공지 (2026.11.21)](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026))
- 찾아본 곳: Together AI 공지, TechInformed, BleepingComputer.

## 3. 재발 방지 점검 포인트

- **AI 코딩 에이전트:** 에이전트가 만든 커밋도 올라가기 전에 비밀값 검사로 막습니다.
- **노출된 키:** 커밋을 되돌리는 데 그치지 말고 키를 바로 폐기합니다.

## 참고 자료

- Together AI, 6~7월 요청 프롬프트 유출 공지 (2026.11.21): https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026
- TechInformed, Together AI 프롬프트 유출과 AI 코딩 에이전트 (2026.11.24): https://techinformed.com/together-ai-links-prompt-leak-to-ai-coding-agent/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
