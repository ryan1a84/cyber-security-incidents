# [사고 기록] Apify (웹 스크래핑 플랫폼, 체코)

> 한 줄 요약: 고객 결제정보 일부·비밀번호 해시·2FA 복구코드·토큰. 탈취 자격증명으로 추가 자격증명 확보 후 계정 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-APIFY |
| 대상 | Apify (웹 스크래핑 플랫폼, 체코) |
| 구분 | 해외 |
| 발생일 | 11.9~11.10 (11.11 발견) |
| 공개일 | 11.12 |
| 유형 | 정보 유출 |
| 피해 | 고객 결제정보 일부·비밀번호 해시·2FA 복구코드·토큰 |
| 원인 | 탈취 자격증명으로 추가 자격증명 확보 후 계정 접근 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 고객 약 9만 1천 곳의 체코 웹 스크래핑 업체 Apify가 11월 12일 일부 고객 정보 접근을 확인했습니다 [공식].
- 피해 계정 수는 밝히지 않았고 대상 고객에게 개별 통지했습니다 [공식].

## 2. 공격 기법

- 공격자는 탈취한 자격증명 하나로 다른 자격증명을 얻어 관련 Apify 계정에 접근했습니다. [공식] ([SecurityWeek, Apify Confirms Customer Data Accessed in Cyberattack (2026.11)](https://www.securityweek.com/apify-confirms-customer-data-accessed-in-cyberattack/))
- 유출 통지에 따르면 솔트 비밀번호 해시, 2FA 복구 코드, Google·GitHub 로그인 토큰도 포함됐습니다. [보도] ([SecurityWeek, Apify Confirms Customer Data Accessed in Cyberattack (2026.11)](https://www.securityweek.com/apify-confirms-customer-data-accessed-in-cyberattack/))
- 회사는 내부 비밀값을 바꾸고 GitHub 등 OAuth 연결을 일부 끊었지만 OAuth가 침투 경로라는 근거는 없다고 했습니다. [공식] ([SecurityWeek, Apify Confirms Customer Data Accessed in Cyberattack (2026.11)](https://www.securityweek.com/apify-confirms-customer-data-accessed-in-cyberattack/))

## 3. 재발 방지 점검 포인트

- **연쇄 자격증명:** 한 계정에서 다른 비밀값을 꺼낼 수 있는 저장 위치를 없애고 금고로 모읍니다.
- **토큰 저장:** 2FA 복구 코드와 OAuth 토큰을 별도 암호화 키로 보관합니다.
- **세션 폐기:** 침해 시 전체 토큰을 한 번에 폐기·재발급할 절차를 둡니다.

## 참고 자료

- SecurityWeek, Apify Confirms Customer Data Accessed in Cyberattack (2026.11.13): https://www.securityweek.com/apify-confirms-customer-data-accessed-in-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
