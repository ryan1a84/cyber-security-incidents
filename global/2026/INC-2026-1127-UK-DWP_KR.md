# [사고 기록] 영국 노동연금부(DWP) (영국)

> 한 줄 요약: 대국민 온라인 서비스 중단(연금·급여 지급은 유지). 미공개. 총리는 AI 도구를 쓴 공격이라고 언급.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1127-UK-DWP |
| 대상 | 영국 노동연금부(DWP) (영국) |
| 구분 | 해외 |
| 발생일 | 11.26 |
| 공개일 | 11.27 |
| 유형 | 서비스 중단 |
| 피해 | 대국민 온라인 서비스 중단(연금·급여 지급은 유지) |
| 원인 | 미공개. 총리는 AI 도구를 쓴 공격이라고 언급 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 영국 노동연금부(DWP)가 11월 26일 의심 활동을 탐지하고 여러 온라인 서비스를 내렸습니다 [공식].
- 고객은 계정 접속, 청구 신청·변경, 증빙 제출을 하지 못했지만 정기 연금·급여 지급은 이어졌습니다 [보도].

## 2. 공격 기법

- 총리는 조사 결과 AI 도구를 쓴 공격으로 보인다고 밝혔습니다. [공식] ([Pensions Age, DWP cyber-attack 'enabled using AI tools', PM confirms (2026.11)](https://www.pensionsage.com/pa/DWP-cyber-attack-enabled-using-AI-tools-PM-confirms.php))
- 개인정보가 빠져나갔다는 증거는 없다고 했습니다. [공식] ([Pensions Age, DWP cyber-attack 'enabled using AI tools', PM confirms (2026.11)](https://www.pensionsage.com/pa/DWP-cyber-attack-enabled-using-AI-tools-PM-confirms.php))
- 침투 방법·취약점 종류는 미공개입니다. 찾아본 곳: Pensions Age, 보안 매체 검색. [보도] ([Pensions Age, DWP cyber-attack 'enabled using AI tools', PM confirms (2026.11)](https://www.pensionsage.com/pa/DWP-cyber-attack-enabled-using-AI-tools-PM-confirms.php))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 대국민 서비스의 외부 노출 지점에 자동화 공격 탐지와 이상 트래픽 차단을 둡니다.
- **서비스 연속성:** 온라인 창구가 멈춰도 지급 업무가 이어지도록 분리 운영합니다.

## 참고 자료

- Pensions Age, DWP cyber-attack 'enabled using AI tools', PM confirms (2026.11.30): https://www.pensionsage.com/pa/DWP-cyber-attack-enabled-using-AI-tools-PM-confirms.php

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
