# [사고 기록] 인스트럭처 (캔버스 LMS, 미국)

> 한 줄 요약: 수천 개 교육기관 학생·교직원 이름·이메일·메시지 유출. 무료 교사 계정 환경 취약점 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0501-INSTRUCTURE-CANVAS |
| 대상 | 인스트럭처 (캔버스 LMS, 미국) |
| 구분 | 해외 |
| 발생일 | 4.29 (탐지), 5.7 2차 공격 |
| 공개일 | 5.1 |
| 유형 | 정보 유출 |
| 피해 | 학생·교직원 이름·이메일·메시지, 수천 개 교육기관 |
| 원인 | 무료 교사 계정 환경의 지원 티켓 취약점 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 교육용 LMS 캔버스(Canvas)를 운영하는 인스트럭처가 5월 1일 무단 접근을 공개했습니다 [공식]. ShinyHunters가 이름을 걸고 협박에 나섰고, 5월 7일 2차 공격 뒤 캔버스를 점검 모드로 내렸습니다 [공식]. SaaS 한 곳을 거쳐 여러 나라 대학·학교가 함께 피해를 본 연쇄 사고입니다 [추정].

## 2. 공격 기법

- 4월 29일 캔버스에서 무단 활동을 탐지해 접근을 끊고 외부 포렌식 업체를 불렀습니다. [공식] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))
- 공격자는 무료 교사(Free-For-Teacher) 계정을 썼고, 이 환경의 지원 티켓 관련 취약점이 악용됐습니다. [공식] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))
- 무료 교사 계정은 기관 검증 없이 만들 수 있었고, 유료 고객과 같은 운영 인프라에서 돌았습니다. [보도] ([Bitdefender, Technical Advisory: ShinyHunters Breach of Instructure Canvas LMS (2026.05)](https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-shinyhunters-breach-instructure-canvas-lms))
- 5월 7일 두 번째 취약점으로 추가 접근을 시도했지만 약 10분 만에 탐지해 막았고, 추가 유출은 없었다고 했습니다. [공식] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))
- 유출 항목은 사용자명·이메일·강좌명·수강 정보·메시지이며, 학습 콘텐츠·과제·자격증명은 빠졌다고 했습니다. [공식] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))
- 공격자는 약 9천 개 학교 2억 7,500만 명분이라고 주장했지만 회사는 확인하지 않았습니다. [주장] ([Bitdefender, Technical Advisory: ShinyHunters Breach of Instructure Canvas LMS (2026.05)](https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-shinyhunters-breach-instructure-canvas-lms))
- 5월 11일 공격자와 합의해 데이터를 돌려받고 삭제 로그를 받았다고 밝혔습니다. [공식] ([Instructure, Security Incident Update (2026.05~09)](https://www.instructure.com/incident_update))

## 3. 재발 방지 점검 포인트

- **무료·체험 테넌트:** 본인 확인 없이 만드는 계정은 유료 고객 운영 환경과 분리합니다.
- **지원 티켓 기능:** 티켓 첨부·조회 API의 테넌트 간 권한 검사를 점검합니다.
- **대량 조회 탐지:** 한 계정이 여러 기관 데이터를 읽으면 바로 차단하도록 기준을 둡니다.

## 참고 자료

- Instructure, Security Incident Update (2026.05~09): https://www.instructure.com/incident_update
- Bitdefender, Technical Advisory: ShinyHunters Breach of Instructure Canvas LMS (2026.05): https://www.bitdefender.com/en-us/blog/businessinsights/technical-advisory-shinyhunters-breach-instructure-canvas-lms
- Privacy Guides, Data Breach Roundup (May 1 - May 7, 2026) (2026.05.11): https://www.privacyguides.org/news/2026/05/11/data-breach-roundup-may-1-may-7-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
