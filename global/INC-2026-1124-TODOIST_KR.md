# [사고 기록] Todoist (할 일 관리 SaaS, Doist)

> 한 줄 요약: 고객 약 6% 이메일·비밀번호 해시·API 토큰. 탈취 자격증명으로 소스 저장소 접근 후 직원 계정으로 클라우드 진입.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1124-TODOIST |
| 대상 | Todoist (할 일 관리 SaaS, Doist) |
| 구분 | 해외 |
| 발생일 | 11.22~11.23 |
| 공개일 | 11.24 |
| 유형 | 정보 유출 |
| 피해 | 고객 약 6% 이메일·비밀번호 해시·API 토큰 |
| 원인 | 탈취 자격증명으로 소스 저장소 접근 후 직원 계정으로 클라우드 진입 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 할 일 관리 서비스 Todoist가 11월 24일 고객 약 6%의 정보가 탈취됐다고 밝혔습니다 [공식].
- 이메일, 비밀번호 해시, 가입일과 함께 API 토큰·Slack 연동 토큰도 빠져나갔습니다 [보도].

## 2. 공격 기법

- 공격자는 탈취 자격증명으로 버전관리 시스템과 소스코드에 접근했습니다. [공식] ([TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11)](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/))
- 이어 직원 접근 통제를 바꾸고 직원 업무 계정으로 클라우드 인프라에 들어갔습니다. [보도] ([TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11)](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/))
- 약 0.001% 사용자는 작업·댓글에서 다른 서비스 자격증명을 검색당했고, Outlook 추가 기능 권한으로 메일 정보도 조회됐습니다. [보도] ([TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11)](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/))
- 소스코드 변조는 없었다고 했습니다. [공식] ([TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11)](https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/))

## 3. 재발 방지 점검 포인트

- **개발 계정:** 버전관리 시스템 계정에 MFA를 걸고 저장소의 클라우드 키를 없앱니다.
- **권한 변경:** 직원 접근 통제 변경을 실시간 경보와 2인 승인으로 막습니다.
- **연동 토큰:** API·연동 토큰을 일괄 폐기하는 절차를 둡니다.

## 참고 자료

- TechCrunch, Todoist confirms 6% of customers' details were stolen in data breach (2026.11.25): https://techcrunch.com/2026/11/25/todoist-confirms-6-of-customers-details-were-stolen-in-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
