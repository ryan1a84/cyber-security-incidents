# [사고 기록] 대만 정부기관 (AI 에이전트 활용 공격, 대만)

> 한 줄 요약: 공무원 계정 비밀번호·법무부 인사 기록 탈취. 사람+AI 에이전트 혼합 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0812-TAIWAN-GOV-AI |
| 대상 | 대만 정부기관 (AI 에이전트 활용 공격, 대만) |
| 구분 | 해외 |
| 발생일 | 7월 |
| 공개일 | 8.12 |
| 유형 | APT·정보 유출 |
| 피해 | 공무원 계정 비밀번호·법무부 인사 기록 탈취 |
| 원인 | 사람+AI 에이전트 혼합 공격, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 대만 디지털발전부가 7월 정부기관을 노린 '비정상 공격'을 탐지했고, 사람의 수작업과 AI 에이전트 공격을 섞은 방식이었다고 밝혔습니다 [공식]. 이스라엘 보안업체 Dream은 같은 시기 아시아 정부(법무부·원자력안전기관 포함)를 노린 AI 에이전트 캠페인을 공개했습니다 [보도].

## 2. 공격 기법

- 디지털발전부는 7월 이상 공격을 탐지했고 산하 국가자통안전연구원이 7월 20일부터 경보를 냈다고 밝혔습니다. [공식] ([Taipei Times(Reuters), AI-driven hacking campaign targets Taiwan government agencies (2026.08)](https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438))
- 공격은 수작업과 'Open Claw' 같은 AI 에이전트 보조 공격을 섞은 혼합 방식이었고, 출처는 '해외'라고만 했습니다. [공식] ([Taipei Times(Reuters), AI-driven hacking campaign targets Taiwan government agencies (2026.08)](https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438))
- Dream은 여러 AI 에이전트가 협업해 4일 동안 원자력안전기관 취약점을 스캔하고, 공무원 비밀번호 수십 건과 법무부 인사 기록을 빼냈다고 밝혔습니다. [보도] ([Taipei Times(Reuters), AI-driven hacking campaign targets Taiwan government agencies (2026.08)](https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438))
- 최초 침투 방법·악용 취약점은 미공개.
- 찾아본 곳: Taipei Times(Reuters) 보도, 디지털발전부 발표 인용.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 자산의 취약점 스캔 결과와 공무원 계정의 MFA 적용 범위를 먼저 점검합니다.
- **탐지:** 짧은 시간에 몰리는 자동화 스캔·로그인 시도를 사람 공격과 따로 묶어 탐지 규칙을 만듭니다.

## 참고 자료

- Taipei Times(Reuters), AI-driven hacking campaign targets Taiwan government agencies (2026.08.13): https://www.taipeitimes.com/News/front/archives/2026/08/13/2003862438

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
