# [사고 기록] Blackboard (학습관리시스템 LMS, 미국)

> 한 줄 요약: 70여 개국 1천 곳 가까운 기관 LMS 중단, 일부 기관 자료 침해 가능성. 싱글사인온(SSO) 설정 문제로 일부 고객 환경 무단 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1226-BLACKBOARD |
| 대상 | Blackboard (학습관리시스템 LMS, 미국) |
| 구분 | 해외 |
| 발생일 | 12.26 |
| 공개일 | 12.26 |
| 유형 | 서비스 중단 |
| 피해 | 70여 개국 1천 곳 가까운 기관 LMS 중단, 일부 기관 자료 침해 가능성 |
| 원인 | 싱글사인온(SSO) 설정 문제로 일부 고객 환경 무단 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 (추정) |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-29 |

## 1. 사건 개요

- 12.26: 침해를 조사하면서 전 세계 LMS를 껐습니다. 미국 정부용 클라우드도 포함됩니다. [보도]
- 12.27 저녁부터 순서대로 복구했습니다. 직접 침해된 기관은 일부라고 했습니다. [보도]
- 보스턴대, 시러큐스대, KU 루벤, 앤트워프대가 중단을 알렸습니다. 국내 이용 기관 피해는 나오지 않았습니다. [보도]

## 2. 공격 기법

- SSO 설정 문제로 일부 고객의 LMS 환경에 접근했습니다. 자세한 내용은 미공개입니다. [보도] ([SecurityWeek, Blackboard 침해로 전 세계 학습 플랫폼 중단 (2026.12.28)](https://www.securityweek.com/blackboard-breach-triggers-global-learning-platform-outage/))
- 찾아본 곳: SecurityWeek, 보안뉴스.

## 3. 재발 방지 점검 포인트

- **SSO 연동:** 응답 서명 검증과 테넌트 확인이 켜져 있는지 다시 봅니다.
- **대학·기관:** LMS가 멈출 때 쓸 과제 제출 방법을 정해 둡니다.

## 참고 자료

- SecurityWeek, Blackboard 침해로 전 세계 학습 플랫폼 중단 (2026.12.28): https://www.securityweek.com/blackboard-breach-triggers-global-learning-platform-outage/
- 보안뉴스, 블랙보드 보안 사고에 LMS 운영 중단 (2026.12.28): https://www.boannews.com/news/articleView.html?idxno=148263

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
