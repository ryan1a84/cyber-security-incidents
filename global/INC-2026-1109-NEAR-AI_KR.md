# [사고 기록] NEAR AI (AI 추론·에이전트 서비스, 미국)

> 한 줄 요약: 약 100명 이름·이메일, 에이전트 18개 대화 기록, 고객 2곳 API 키. 추론 엔진 SGLang의 원격 코드 실행 취약점.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1109-NEAR-AI |
| 대상 | NEAR AI (AI 추론·에이전트 서비스, 미국) |
| 구분 | 해외 |
| 발생일 | 11.8 |
| 공개일 | 11.09 |
| 유형 | 취약점 악용 |
| 피해 | 약 100명 이름·이메일, 에이전트 18개 대화 기록, 고객 2곳 API 키 |
| 원인 | 추론 엔진 SGLang의 원격 코드 실행 취약점 |
| 피해 규모 | 작음 |
| 공격 비용 | 높음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 (추정) |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 11.8: 추론 서버 한 대가 뚫린 뒤 종료된 Private Chat 서비스의 내부 시스템까지 닿았습니다. 일부는 요금제와 잔액도 포함됩니다. [보도]
- 그날 이 서버가 처리하던 요청은 기밀 모드까지 공격자가 볼 수 있었습니다. 저장된 대화와 파일에 접근한 정황은 없다고 했습니다. [보도]
- 11.9 사고 보고서를 내고 이용자에게 따로 알렸습니다. [보도]

## 2. 공격 기법

- 공격자는 오픈소스 추론 엔진 SGLang의 원격 코드 실행 취약점으로 들어왔습니다. [보도] ([The Block, NEAR AI SGLang 취약점으로 계정 정보 노출 (2026.11.10)](https://theblock.co/news/defi/2026-11-10-near-ai-security-breach-437002))
- 보도 시점에 CVE 번호가 없었고 회사가 개발사에 알렸습니다. 제로데이로 추정합니다. [추정] ([Daily Security Review, SGLang 취약점 악용과 NEAR AI (2026.11.11)](https://dailysecurityreview.com/resources/sglang-rce-flaw-exploited-to-breach-near-ai-18-agents-exposed/))
- 찾아본 곳: The Block, ForkLog, Daily Security Review. 회사 보고서 원문은 읽지 못함.

## 3. 재발 방지 점검 포인트

- **추론 엔진:** 추론 서버를 인터넷에 바로 열지 않고, 내부 시스템으로 나가는 통신을 막습니다.
- **종료 서비스:** 끝난 서비스의 이용자 자료와 내부 시스템을 함께 정리합니다.

## 참고 자료

- The Block, NEAR AI SGLang 취약점으로 계정 정보 노출 (2026.11.10): https://theblock.co/news/defi/2026-11-10-near-ai-security-breach-437002
- ForkLog, NEAR AI 이용자 약 100명 유출 (2026.11.10): https://forklog.com/en/near-ai-reports-data-breach-affecting-around-100-users-after-ai-server-hack/
- Daily Security Review, SGLang 취약점 악용과 NEAR AI (2026.11.11): https://dailysecurityreview.com/resources/sglang-rce-flaw-exploited-to-breach-near-ai-18-agents-exposed/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
