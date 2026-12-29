# [사고 기록] Mercor (AI 채용·데이터 라벨링, 미국)

> 한 줄 요약: AI 데이터 업체가 LiteLLM 변조 패키지 연쇄 피해를 확인. Lapsus$가 내부 자료 공개 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0331-MERCOR |
| 대상 | Mercor (AI 채용·데이터 라벨링, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 3.31 |
| 유형 | 공급망 |
| 피해 | 보안 사고 확인, Lapsus$가 Slack·티켓 자료 공개 주장 |
| 원인 | LiteLLM 공급망 공격 경유 침해 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 기업가치 100억 달러 AI 인재·데이터 업체 Mercor가 3월 31일 LiteLLM 공급망 공격과 연결된 보안 사고를 확인했습니다 [공식].
- 회사는 자신을 LiteLLM 침해로 피해를 본 "수천 개 회사 중 하나"라고 했습니다 [공식].
- 11월 말 두 번째 침해는 별건으로 기록했습니다(INC-2026-1215-MERCOR-2).

## 2. 공격 기법

- LiteLLM 패키지에 심긴 악성코드는 TeamPCP와 연결됐고 몇 시간 만에 삭제됐습니다. [보도] ([TechCrunch, Mercor says it was hit by cyberattack tied to compromise of open source LiteLLM project (2026.3)](https://techcrunch.com/2026/03/31/mercor-says-it-was-hit-by-cyberattack-tied-to-compromise-of-open-source-litellm-project/))
- Lapsus$가 유출 사이트에 범행을 주장했고, TechCrunch가 본 샘플에는 Slack 자료·티켓 자료·AI와 계약자 대화 영상이 있었습니다. [주장] ([TechCrunch, Mercor says it was hit by cyberattack tied to compromise of open source LiteLLM project (2026.3)](https://techcrunch.com/2026/03/31/mercor-says-it-was-hit-by-cyberattack-tied-to-compromise-of-open-source-litellm-project/))
- 회사는 Lapsus$ 주장과의 관련성, 고객·계약자 정보 접근 여부에 답하지 않았습니다. [보도] ([TechCrunch, Mercor says it was hit by cyberattack tied to compromise of open source LiteLLM project (2026.3)](https://techcrunch.com/2026/03/31/mercor-says-it-was-hit-by-cyberattack-tied-to-compromise-of-open-source-litellm-project/))

## 3. 재발 방지 점검 포인트

- **오픈소스 의존성:** AI 라이브러리도 해시 고정 버전만 설치하고 새 버전은 검증 뒤 반영합니다.
- **비밀값 교체:** 변조 패키지가 돈 환경의 클라우드 키·Slack·티켓 시스템 토큰을 모두 교체합니다.

## 참고 자료

- TechCrunch, Mercor says it was hit by cyberattack tied to compromise of open source LiteLLM project (2026.3.31): https://techcrunch.com/2026/03/31/mercor-says-it-was-hit-by-cyberattack-tied-to-compromise-of-open-source-litellm-project/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
