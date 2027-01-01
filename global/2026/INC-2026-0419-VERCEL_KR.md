# [사고 기록] Vercel (미국)

> 한 줄 요약: 내부 시스템·일부 고객 환경변수 노출. 외부 AI 도구 OAuth 앱을 거쳐 직원 계정 탈취.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0419-VERCEL |
| 대상 | Vercel (미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 4.19 |
| 유형 | 공급망 |
| 피해 | 내부 시스템·일부 고객 환경변수 노출 |
| 원인 | Context.ai OAuth 앱 침해로 직원 계정 탈취 |
| 피해 규모 | 중간 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 프론트엔드 클라우드 Vercel의 직원이 쓰던 AI 도구 Context.ai가 뚫리면서, 그 OAuth 앱으로 직원 Google Workspace 계정이 넘어가 내부 환경까지 들어갔습니다 [공식]. 암호화되지 않은 일부 고객 환경변수가 노출돼 고객사 비밀값 교체가 필요해졌습니다 [공식].

## 2. 공격 기법

- AI 플랫폼 Context.ai 침해로 이 서비스의 Google Workspace OAuth 앱을 통해 Vercel 직원의 Google Workspace 계정이 넘어갔습니다. [공식] ([BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19)](https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/))
- 공격자는 이 계정으로 내부 환경에 들어가 '민감(sensitive)' 표시가 없어 저장 시 암호화되지 않은 환경변수를 열거하며 접근을 넓혔습니다. [공식] ([BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19)](https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/))
- 직원 정보·내부 로그와 일부 환경변수가 조회됐고, 가장 민감한 비밀값은 포함되지 않았다고 했습니다. [보도] ([Check Point Research, 27th April – Threat Intelligence Report (2026.4.27)](https://research.checkpoint.com/2026/27th-april-threat-intelligence-report/))
- Vercel은 악성 OAuth 앱 ID를 공개하고 고객에게 환경변수 점검·민감 변수 설정·비밀값 교체를 권고했습니다. [공식] ([BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19)](https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/))
- ShinyHunters를 자칭한 판매자가 액세스 키·소스코드·NPM·GitHub 토큰을 판다고 주장했으나 확인되지 않았습니다. [주장] ([BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19)](https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/))

## 3. 재발 방지 점검 포인트

- **서드파티 OAuth 앱:** Google Workspace에 연결되는 외부 AI 도구 OAuth 앱을 허용 목록으로만 열고 권한 범위를 줄입니다.
- **배포 환경변수:** API 키·토큰은 모두 암호화 저장(민감 변수)으로 두고, 노출되면 바로 교체합니다.
- **계정 이상 징후:** 직원 계정의 내부 콘솔·환경변수 대량 조회를 탐지합니다.

## 참고 자료

- BleepingComputer, Vercel confirms breach as hackers claim to be selling stolen data (2026.4.19): https://www.bleepingcomputer.com/news/security/vercel-confirms-breach-as-hackers-claim-to-be-selling-stolen-data/
- Check Point Research, 27th April – Threat Intelligence Report (2026.4.27): https://research.checkpoint.com/2026/27th-april-threat-intelligence-report/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
