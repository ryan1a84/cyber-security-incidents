# [사고 기록] OpenCode (AI 코딩 도구, 웹 콘솔, 미국)

> 한 줄 요약: 콘솔 이용자 1.4%의 AI 업체 API 키 노출, 계정당 수백~1,700달러 도용 신고. 폐기 예정이던 옛 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1017-OPENCODE |
| 대상 | OpenCode (AI 코딩 도구, 웹 콘솔, 미국) |
| 구분 | 해외 |
| 발생일 | 10.17 |
| 공개일 | 10.17 |
| 유형 | 정보 유출 |
| 피해 | 콘솔 이용자 1.4%의 AI 업체 API 키 노출, 계정당 수백~1,700달러 도용 신고 |
| 원인 | 폐기 예정이던 옛 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 10.17: 이용자가 콘솔에 저장한 OpenAI·Anthropic·Google 등의 API 키가 노출됐습니다. 이르면 09:30(한국시간)부터입니다. [보도]
- 회사는 같은 날 공지하고 대상자에게 메일을 보냈습니다. 앱과 명령줄 도구는 영향이 없다고 했습니다. [보도]
- AI 업체들은 노출된 키를 막았고 OpenCode는 도용 요금을 환불하고 있다고 했습니다. [보도]

## 2. 공격 기법

- 폐기하려던 옛 시스템이 뚫렸습니다. 들어온 방법과 키 암호화 여부는 미공개입니다. [보도] ([Vibe Incidents, OpenCode 콘솔 키 노출 정리 (2026.10)](https://vibeincidents.com/incidents/opencode-provider-key-exposure-2026-10/))
- 회사는 AI 모델 출력을 대량으로 모으는 증류(distillation) 공격과 관련 있다고 했습니다. 근거는 밝히지 않았습니다. [보도] ([TechCrunch, AI 코딩 도구 OpenCode 해킹과 요금 도용 (2026.10.19)](https://techcrunch.com/2026/10/19/hackers-hit-ai-coding-tool-opencode-running-up-charges-on-users-ai-accounts/))
- 찾아본 곳: TechCrunch, BleepingComputer, Vibe Incidents. 회사 X 공지는 직접 읽지 못함.

## 3. 재발 방지 점검 포인트

- **이용 고객:** 콘솔에 저장했던 AI 업체 키를 각 업체에서 폐기하고 요금을 확인합니다.
- **폐기 예정 시스템:** 서비스를 멈추기 전이라도 저장된 고객 키부터 지웁니다.

## 참고 자료

- TechCrunch, AI 코딩 도구 OpenCode 해킹과 요금 도용 (2026.10.19): https://techcrunch.com/2026/10/19/hackers-hit-ai-coding-tool-opencode-running-up-charges-on-users-ai-accounts/
- BleepingComputer, OpenCode 해킹으로 API 키 노출 (2026.10.19): https://bleepingcomputer.com/news/security/opencode-hack-exposes-api-keys-amid-ai-distillation-attacks
- Vibe Incidents, OpenCode 콘솔 키 노출 정리 (2026.10): https://vibeincidents.com/incidents/opencode-provider-key-exposure-2026-10/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
