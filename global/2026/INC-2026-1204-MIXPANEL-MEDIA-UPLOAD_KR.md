# [사고 기록] Mixpanel (제품 분석 SaaS, 미국)

> 한 줄 요약: 일부 고객 계정 무단 활동, 전 고객 API 키 재발급. 웹앱에 쓴 오픈소스 구성요소 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1204-MIXPANEL-MEDIA-UPLOAD |
| 대상 | Mixpanel (제품 분석 SaaS, 미국) |
| 구분 | 해외 |
| 발생일 | 11.26 |
| 공개일 | 12.4 |
| 유형 | 공급망 |
| 피해 | 일부 고객 계정 무단 활동, 전 고객 API 키 재발급 |
| 원인 | 웹앱에 쓴 오픈소스 구성요소 취약점 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 제품 분석 SaaS Mixpanel이 웹 애플리케이션 취약점 공격을 받아 일부 고객 계정에서 무단 활동이 있었다고 고객에게 알렸습니다 [공식].
- 고객·내부 자격증명을 모두 재설정해 고객사 연동이 끊겼고, 국내에선 에어프레미아가 영향을 받았습니다(국내 표 별도 기록).

## 2. 공격 기법

- 11월 26일부터 공격자가 미디어 업로드 엔드포인트를 노렸고, 웹앱에 쓰는 제3자 오픈소스 소프트웨어 취약점을 악용했습니다. 취약한 구성요소 이름은 미공개입니다. [공식] ([SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12)](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/))
- 11월 30일 탐지해 공격 IP를 차단했고 12월 1일 취약점을 고쳤습니다. 12월 4일부터 고객에게 메일로 알렸습니다. [공식] ([SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12)](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/))
- 전 사용자 로그아웃, 고객·내부 자격증명 재설정, 서드파티 OAuth 접근 취소, 캐시 삭제를 했고 기존 API secret·OAuth 토큰·서비스 계정 자격증명은 되살리지 않습니다. [공식] ([SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12)](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/))
- 피해는 일부 고객이라고 했지만 고객 데이터 유출 여부와 고객 수는 밝히지 않았습니다. [보도] ([SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12)](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/))

## 3. 재발 방지 점검 포인트

- **업로드 엔드포인트:** 파일 업로드 처리에 쓰는 오픈소스 라이브러리를 SBOM으로 관리하고 보안 패치를 빠르게 반영합니다.
- **연동 키:** 분석 SaaS용 API secret·서비스 계정 키는 정기 교체하고, 키가 바뀌어도 연동이 멈추지 않게 교체 절차를 미리 만듭니다.
- **넘기는 데이터:** 분석 SaaS로 보내는 이벤트에서 개인정보 항목을 빼거나 가명 처리합니다.

## 참고 자료

- SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12.7): https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
