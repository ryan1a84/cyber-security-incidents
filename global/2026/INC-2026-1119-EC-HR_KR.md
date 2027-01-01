# [사고 기록] 유럽연합 집행위원회 HR 시스템 (EU(벨기에))

> 한 줄 요약: 인사(Sysper)·의료비 환급 시스템 10일 이상 중단. 미공개. 대변인은 AI 도구를 쓴 공격이라고 언급.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1119-EC-HR |
| 대상 | 유럽연합 집행위원회 HR 시스템 (EU(벨기에)) |
| 구분 | 해외 |
| 발생일 | 10.22 탐지 (10.26 확인) |
| 공개일 | 11.19 |
| 유형 | 서비스 중단 |
| 피해 | 인사(Sysper)·의료비 환급 시스템 10일 이상 중단 |
| 원인 | 미공개. 대변인은 AI 도구를 쓴 공격이라고 언급 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- EU 집행위원회가 사이버 공격으로 여러 내부 앱을 내렸다가 대부분 복구했다고 밝혔습니다 [공식].
- Politico는 인사 시스템 Sysper, 의료비 환급 MyPMO, 번역 시스템이 10일 넘게 멈췄다고 보도했습니다 [보도].

## 2. 공격 기법

- 대변인은 공격자가 AI 도구를 썼다고 확인했지만 도구 이름은 밝히지 않았습니다. [공식] ([SecurityWeek, European Commission Confirms AI-Assisted Cyberattack Disrupted Services (2026.11)](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/))
- 직원 데이터 유출 증거는 없다고 했고, 몸값 요구도 모른다고 했습니다. [공식] ([SecurityWeek, European Commission Confirms AI-Assisted Cyberattack Disrupted Services (2026.11)](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: SecurityWeek, 보안 매체 검색. [보도] ([SecurityWeek, European Commission Confirms AI-Assisted Cyberattack Disrupted Services (2026.11)](https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 인사·급여 시스템에 닿는 관리자 계정과 외부 접근 경로를 점검합니다.
- **AI 자동화 공격:** 짧은 시간에 많은 엔드포인트를 훑는 자동화 정찰을 탐지 규칙에 넣습니다.

## 참고 자료

- SecurityWeek, European Commission Confirms AI-Assisted Cyberattack Disrupted Services (2026.11.20): https://www.securityweek.com/european-commission-confirms-ai-assisted-cyberattack-disrupted-services/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
