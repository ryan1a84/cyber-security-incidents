# [사고 기록] 오렌지카운티 소방청 OCFA (캘리포니아주, 미국)

> 한 줄 요약: 대외 웹사이트 중단, 119 출동·직원 정보 영향 없음. 대외 웹사이트 비인가 활동, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-OC-FIRE-AUTHORITY |
| 대상 | 오렌지카운티 소방청 OCFA (캘리포니아주, 미국) |
| 구분 | 해외 |
| 발생일 | 12.8 탐지 |
| 공개일 | 12.17 |
| 유형 | 무단 접근 |
| 피해 | 대외 웹사이트 중단, 119 출동·직원 정보 영향 없음 |
| 원인 | 대외 웹사이트 비인가 활동, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 캘리포니아주 오렌지카운티 소방청은 12월 8일 대외 웹사이트에서 비인가 활동을 발견했고, 언론 질의를 받은 뒤인 12월 17일 이를 인정했습니다. [보도]
- 본 사이트는 예비 페이지로 바뀌었습니다. 911 출동에는 영향이 없었고 직원 개인정보도 접근되지 않았다고 밝혔습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Voice of OC, OC Fire Authority Hacked, Officials Say Emergency Response Not Impacted (2026.12)](https://voiceofoc.org/2026/12/oc-fire-authority-hacked-officials-say-emergency-response-not-impacted/))
- 찾아본 곳: Voice of OC.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 웹사이트를 다시 열기 전에 웹셸과 변조 파일을 점검합니다.
- **사고 공지 기준:** 주민 피해가 없어 보여도 공공기관은 웹사이트 침해를 며칠 안에 알리는 기준을 둡니다.

## 참고 자료

- Voice of OC, OC Fire Authority Hacked, Officials Say Emergency Response Not Impacted (2026.12.17): https://voiceofoc.org/2026/12/oc-fire-authority-hacked-officials-say-emergency-response-not-impacted/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
