# [사고 기록] Zapier (업무 자동화 플랫폼, 사내 분석 도구 Looker, 미국)

> 한 줄 요약: 고객 이름·이메일·해시 비밀번호, 자동화 설정에 직접 넣은 API 키 노출 가능성, 규모 미공개. 직원 계정으로 사내 분석 도구 조회.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2027-0101-ZAPIER |
| 대상 | Zapier (업무 자동화 플랫폼, 사내 분석 도구 Looker, 미국) |
| 구분 | 해외 |
| 발생일 | 2026.3.30~2026.7.27 |
| 공개일 | 1.1 |
| 유형 | 계정 탈취 |
| 피해 | 고객 이름·이메일·해시 비밀번호, 자동화 설정에 직접 넣은 API 키 노출 가능성, 규모 미공개 |
| 원인 | 직원 계정으로 사내 분석 도구 조회 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 2026.3.30~7.27: 외부인이 직원 계정으로 사내 분석 도구에 들어가 고객 기록을 조회했습니다. [공식]
- 2026.12.31 14:15(미국 태평양시): 공지했습니다. 한국 시간으로는 2027.1.1입니다. [공식]
- 자동화 단계에 직접 적은 키·토큰은 노출된 것으로 보라고 했습니다. 멈추거나 지운 자동화도 포함됩니다. [공식]
- 고객사 수는 밝히지 않았습니다. 여러 회사 시스템을 잇는 플랫폼이라 규모를 큼으로 적었습니다. [추정]

## 2. 공격 기법

- 공격자는 직원 계정의 기존 권한으로 Looker에서 데이터를 조회했습니다. 계정을 얻은 방법은 미공개입니다. [공식] ([Zapier, Security Bulletin: Unauthorized access to internal analytics tool (2026.12.31)](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool))
- 회사는 세션을 끊고 분석 도구에 SSO와 MFA를 예외 없이 걸었습니다. [공식] ([Zapier, Security Bulletin: Unauthorized access to internal analytics tool (2026.12.31)](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool))
- 찾아본 곳: Zapier 공지, The Hacker News.

## 3. 재발 방지 점검 포인트

- **Zapier 이용사:** 자동화 단계에 직접 적은 키와 토큰을 모두 바꾸고 연결 계정 방식으로 옮깁니다.
- **사내 분석 도구:** 고객 데이터가 모이는 BI 도구에도 MFA와 대량 조회 알림을 겁니다.

## 참고 자료

- Zapier, Security Bulletin: Unauthorized access to internal analytics tool (2026.12.31): https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool
- The Hacker News, Zapier Breach Exposes Customer Records (2027.1.1): https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html

---
원본: 보안사고 기록 (건별), 2027년
