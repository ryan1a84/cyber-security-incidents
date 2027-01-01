# [사고 기록] CSE (은행 223곳 공용 전산 컨소시엄, 이탈리아)

> 한 줄 요약: 온라인 이용자 500만 명 은행 앱·인터넷뱅킹 제한, 유출 없음. AI 에이전트 공격 탐지 뒤 예방 차단, 방법 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-CSE-BANKING |
| 대상 | CSE (은행 223곳 공용 전산 컨소시엄, 이탈리아) |
| 구분 | 해외 |
| 발생일 | 12.24 |
| 공개일 | 12.28 |
| 유형 | 서비스 중단 |
| 피해 | 온라인 이용자 500만 명 은행 앱·인터넷뱅킹 제한, 유출 없음 |
| 원인 | AI 에이전트 공격 탐지 뒤 예방 차단, 방법 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 12.24: 공격을 탐지하고 앱·인터넷뱅킹과 해외 접속을 막았습니다. [보도]
- 방카 제네랄리, 카사 디 라벤나, 방카 디 피아첸차 등 고객이 성탄 연휴에 앱을 못 썼습니다. [보도]
- 12.29: CSE 대표가 공격을 확인하고 자료나 돈은 나가지 않았다고 했습니다. [보도]

## 2. 공격 기법

- 공격자는 AI와 AI 에이전트를 썼고 싱가포르 등 동아시아에서 접속했습니다. 구체적 방법은 미공개입니다. [보도] ([Quotidiano Nazionale, CSE 공격에 500만 명 온라인 이용 차단 (2026.12.28)](https://www.quotidiano.net/economia/attacco-hacker-al-consorzio-cse-bloccati-5-milioni-di-clienti-online-nibim10g))
- 찾아본 곳: Quotidiano Nazionale, Cyber Security 360.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 공용 전산에 기대는 은행은 앱이 막혔을 때 쓸 이체·카드 정지 창구를 따로 둡니다.

## 참고 자료

- Quotidiano Nazionale, CSE 공격에 500만 명 온라인 이용 차단 (2026.12.28): https://www.quotidiano.net/economia/attacco-hacker-al-consorzio-cse-bloccati-5-milioni-di-clienti-online-nibim10g
- Cyber Security 360, CSE 공격 정리 (2026.12.29): https://www.cybersecurity360.it/nuove-minacce/attacco-a-cse-che-cosa-si-sa-del-blocco-su-milioni-di-conti-correnti/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
