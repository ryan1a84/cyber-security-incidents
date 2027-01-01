# [사고 기록] 메인주 노동부 (실업급여 시스템 ReEmployME, 미국)

> 한 줄 요약: 실업급여 온라인 신청 2주 넘게 중단, 지급 지연, 유출 여부 미공개. 의심 활동 급증으로 시스템 차단, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1216-MAINE-LABOR-UI |
| 대상 | 메인주 노동부 (실업급여 시스템 ReEmployME, 미국) |
| 구분 | 해외 |
| 발생일 | 12.14 |
| 공개일 | 12.16 |
| 유형 | 서비스 중단 |
| 피해 | 실업급여 온라인 신청 2주 넘게 중단, 지급 지연, 유출 여부 미공개 |
| 원인 | 의심 활동 급증으로 시스템 차단, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.14: 의심 활동이 늘어 시스템을 내렸습니다. 신청은 전화로 받습니다. [보도]
- 12.24: 손으로 처리해 지급을 다시 시작했습니다. 12.14~12.23 전화 신청자의 약 32%가 받았습니다. [보도]
- 여러 주의 실업급여 시스템을 노린 공격의 하나라고 했습니다. 연방 기관이 수사 중입니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Maine Public, unemployment system offline due to cyberattack (2026.12.16)](https://www.mainepublic.org/maine/2026-12-16/maines-unemployment-system-temporarily-offline-due-to-cyberattack))
- 찾아본 곳: Maine Public, Bangor Daily News.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 급여 계좌 변경과 대량 로그인 시도를 묶어 경보를 냅니다.
- **지급 연속성:** 전산 없이 지급할 명단과 승인 절차를 미리 만들어 둡니다.

## 참고 자료

- Maine Public, unemployment system offline due to cyberattack (2026.12.16): https://www.mainepublic.org/maine/2026-12-16/maines-unemployment-system-temporarily-offline-due-to-cyberattack
- Bangor Daily News, Maine restarts unemployment payments (2026.12.28): https://www.bangordailynews.com/2026/12/28/politics/state-politics/maine-restarts-unemployment-payments-after-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
