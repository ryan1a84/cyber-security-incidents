# [사고 기록] Ivanti (클라우드 ITSM 서비스, 미국)

> 한 줄 요약: 고객이 맡긴 연동 자격증명 유출, 고객 MS 365 접속, 서비스 중단. 연동 자격증명 DB 접근 후 앱 시크릿으로 고객사 접속, 최초 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1221-IVANTI-ITSM-CLOUD |
| 대상 | Ivanti (클라우드 ITSM 서비스, 미국) |
| 구분 | 해외 |
| 발생일 | 12.17 탐지 |
| 공개일 | 12.21 |
| 유형 | 정보 유출 |
| 피해 | 고객이 맡긴 연동 자격증명 유출, 고객 MS 365 접속, 서비스 중단 |
| 원인 | 연동 자격증명 DB 접근 후 앱 시크릿으로 고객사 접속, 최초 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간(추정) |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 계정·키·세션 (추정) |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- Ivanti는 12.17 클라우드 ITSM 환경 1곳에서 이상 활동을 탐지했고, 12.20 다른 환경에서도 확인되자 12.21 상용 ITSM 클라우드를 중단했습니다. [보도]
- 고객이 메일·로그인·업무 시스템 연동용으로 맡긴 자격증명 DB에 공격자가 접근했습니다. 고객 수백 곳이 도용 시도를 신고했고, 실제 접속된 고객 수는 미공개입니다. [보도]
- Ivanti는 모든 상용 ITSM 고객에게 맡긴 자격증명을 유출된 것으로 보고 교체하라고 안내했습니다. 12.23 기준 13개 환경이 중단 상태였습니다. [보도]

## 2. 공격 기법

- 훔친 앱 클라이언트 시크릿으로 고객 MS 365에 바로 로그인했습니다. 사용자 로그인이 아니어서 MFA 요청이 뜨지 않았습니다. [보도] ([Help Net Security, AI-driven attack forces Ivanti to shut down its cloud ITSM platform (2026.12)](https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/))
- Microsoft Graph로 사용자·관리자 역할을 조회하고, 메일함에서 password, secret, VPN 같은 단어를 검색해 메일을 가져갔습니다. [보도] ([Help Net Security, AI-driven attack forces Ivanti to shut down its cloud ITSM platform (2026.12)](https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/))
- 다른 앱에 새 시크릿과 인증서를 추가해, 원래 자격증명을 바꿔도 남는 접근 경로를 만들었습니다. [보도] ([The Hacker News, Hackers Behind Ivanti Breach Signed In to Microsoft Tenants Using App Secrets They Created (2026.12)](https://thehackernews.com/2026/12/hackers-behind-ivanti-breach-signed-in.html))
- Ivanti는 AI 공격 도구(ARTEX 등)를 쓴 자동화 공격이며 제로데이는 아닌 것으로 본다고 밝혔습니다. DB에 처음 접근한 방법은 미공개입니다. [보도] ([Help Net Security, AI-driven attack forces Ivanti to shut down its cloud ITSM platform (2026.12)](https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/))
- 찾아본 곳: Help Net Security, The Hacker News, Ivanti 공지(본문 열리지 않음).

## 3. 재발 방지 점검 포인트

- **연동 자격증명 교체:** ITSM에 맡긴 메일·SSO·업무 시스템 자격증명을 모두 교체하고 이전 값은 폐기합니다.
- **추가된 시크릿 점검:** 12.17 이후 Entra ID 앱에 추가된 시크릿·인증서·소유자·권한을 확인해 승인하지 않은 것은 지웁니다.
- **앱 권한 최소화:** 연동 앱에는 전체 메일함 권한 대신 필요한 메일함만 허용하고, 접속 IP를 제한합니다.

## 참고 자료

- Help Net Security, AI-driven attack forces Ivanti to shut down its cloud ITSM platform (2026.12.23): https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/
- The Hacker News, Hackers Behind Ivanti Breach Signed In to Microsoft Tenants Using App Secrets They Created (2026.12.23): https://thehackernews.com/2026/12/hackers-behind-ivanti-breach-signed-in.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
