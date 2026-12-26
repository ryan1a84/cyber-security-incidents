# [사고 기록] 1Password (미국)

> 한 줄 요약: 일부 고객 계정 정보·복구 토큰, 소스코드 유출. 볼트 영향 없음. 직원 GitHub 계정 탈취 → 백엔드에 악성 코드 배포, CI/CD 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1125-1PASSWORD |
| 대상 | 1Password (미국) |
| 구분 | 해외 |
| 발생일 | 미공개 (11.19 조사 시작) |
| 공개일 | 11.25 |
| 유형 | 정보 유출 |
| 피해 | 일부 고객 계정 정보·복구 토큰, 소스코드 유출. 볼트 영향 없음 |
| 원인 | 직원 GitHub 계정 탈취 → 백엔드에 악성 코드 배포, CI/CD 접근 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 비밀번호 관리 서비스 1Password가 직원의 회사 GitHub 계정 탈취로 소스코드와 고객 계정 메타데이터가 빠져나갔다고 밝혔습니다 [공식].
- 고객 볼트 내용과 앱·브라우저 확장은 영향이 없다고 했습니다 [공식]. 피해 고객 수는 공개하지 않았습니다.
- 후속(12.18): 시작은 11월 14일 가짜 채용 면접 과제였습니다. 개발자 개인 기기가 감염된 뒤 SSH로 업무용 기기에 옮겨가 GitHub 토큰을 훔쳤습니다 [보도].

## 2. 공격 기법

- 공격자는 직원의 회사 GitHub 계정을 탈취해 비공개 소스코드를 가져갔습니다. 계정을 어떻게 탈취했는지는 밝히지 않았습니다. [공식] ([The Register, Hackers help themselves to 1Password's source code and customer data (2026.11)](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317))
- 이 접근으로 백엔드 서비스에 악성 코드를 배포해 고객 정보를 빼냈습니다. [공식] ([The Register, Hackers help themselves to 1Password's source code and customer data (2026.11)](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317))
- 제품 운영용 자격증명이 있는 CI/CD 인프라에도 접근했고, 회사는 노출 가능성이 있는 자격증명을 교체·폐기했습니다. [공식] ([The Register, Hackers help themselves to 1Password's source code and customer data (2026.11)](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317))
- 유출 항목은 로그인 이름·이메일, 계정 ID, 생성·최종 접속 시각, 초대·프로비저닝·복구 메일의 토큰입니다. 회사는 토큰만으로는 로그인할 수 없다고 했습니다. [공식] ([The Register, Hackers help themselves to 1Password's source code and customer data (2026.11)](https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317))

## 3. 재발 방지 점검 포인트

- **개발자 계정:** 회사 GitHub 계정에 피싱 방지 MFA를 걸고, 개인 토큰 범위와 수명을 줄입니다.
- **배포 경로:** GitHub 권한만으로 운영 백엔드에 코드가 배포되지 않게 리뷰·서명 단계를 강제합니다.
- **CI/CD 시크릿:** 빌드 파이프라인 시크릿을 단기 자격증명으로 바꾸고 접근 기록을 감시합니다.

## 참고 자료

- The Register, Hackers help themselves to 1Password's source code and customer data (2026.11.26): https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317
- SecurityWeek, Fake Job Interview Led to 1Password Data Breach (2026.12.18): https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
