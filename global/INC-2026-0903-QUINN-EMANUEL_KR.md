# [사고 기록] Quinn Emanuel 로펌 (미국)

> 한 줄 요약: 미 대형 로펌 Quinn Emanuel에서 사회공학으로 계정 하나가 뚫려 한 소프트웨어의 저장 파일이 무단 열람됨. 소송 상대(Muddy Waters) 파일도 포함.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0903-QUINN-EMANUEL |
| 대상 | Quinn Emanuel 로펌 (미국) |
| 구분 | 해외 |
| 발생일 | 8.14 |
| 공개일 | 9.3 |
| 유형 | 정보 유출 |
| 피해 | 소송 관련 고객 문서 일부 유출(규모 미공개) |
| 원인 | 사회공학으로 사용자 계정 1개 탈취, 앱 저장 파일 접근 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Quinn Emanuel은 미국 대형 소송 로펌입니다. 8월 14일 제3자가 계정 하나로 한 소프트웨어에 저장된 파일에 접근했고, 일부 고객 문서가 피해를 봤다고 회사가 밝혔습니다 [공식].
- 같은 시기 McDermott도 사용자 1명이 당한 사회공학 사고를 버몬트주 법무장관에 신고했고, 미 대형 로펌을 노린 사고가 잇따랐습니다 [보도].

## 2. 공격 기법

- 회사는 "일시적으로 탈취된 사용자 계정 1개를 통해 소프트웨어 1종의 저장 파일에 무단 접근"한 사고라고 설명했습니다. [공식] ([Cybernews, Quinn Emanuel, McDermott data breaches (Reuters 인용) (2026.9)](https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/))
- 두 로펌 모두 사회공학 사고라고 했지만 피싱인지 전화 사칭인지 등 구체 수법은 밝히지 않았습니다. [보도] ([Cybernews, Quinn Emanuel, McDermott data breaches (Reuters 인용) (2026.9)](https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/))
- 8월 25일자 서신에 따르면 플로리다 소송에서 확보한 Muddy Waters 측 파일 일부가 영향을 받았습니다. [보도] ([Cybernews, Quinn Emanuel, McDermott data breaches (Reuters 인용) (2026.9)](https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/))
- 영향받은 당사자에게 알렸고 무단 접근은 더 이상 없으며, 수사기관에도 알렸다고 했습니다. [공식] ([Cybernews, Quinn Emanuel, McDermott data breaches (Reuters 인용) (2026.9)](https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/))
- GRC Solutions는 이 사고를 9월 3일 공개된 피싱·사회공학 사고로 분류했습니다. [보도] ([GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10)](https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/))

## 3. 재발 방지 점검 포인트

- **사용자 계정:** 문서 관리 앱 로그인에 피싱에 강한 MFA를 걸고, 헬프데스크 경유 재설정은 본인 확인을 다시 거칩니다.
- **문서 저장소:** 한 계정이 평소보다 많은 사건 파일을 내려받으면 바로 알림을 띄웁니다.
- **피해 줄이기:** 소송 상대방 자료처럼 민감한 파일은 사건 담당자만 열 수 있게 권한을 나눕니다.

## 참고 자료

- Cybernews, Quinn Emanuel, McDermott data breaches (Reuters 인용) (2026.9.4): https://cybernews.com/security/quinn-emanuel-mcdermott-data-breaches/
- GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
