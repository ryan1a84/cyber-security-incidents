# [사고 기록] Caixa Geral de Depósitos (국영은행, 포르투갈)

> 한 줄 요약: 은행 누리집·앱 중단, 카드 결제는 정상. 사이버 공격 탐지 후 예방 차단, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1220-CAIXA-GERAL-DEPOSITOS |
| 대상 | Caixa Geral de Depósitos (국영은행, 포르투갈) |
| 구분 | 해외 |
| 발생일 | 12.20 |
| 공개일 | 12.20 |
| 유형 | 서비스 중단 |
| 피해 | 은행 누리집·앱 중단, 카드 결제는 정상 |
| 원인 | 사이버 공격 탐지 후 예방 차단, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 포르투갈 국영은행 CGD가 12.20 사이버 공격을 탐지해 누리집과 앱을 예방 차원에서 중단했습니다. [보도]
- 체크·신용카드는 정상 작동했고, 고객 정보나 계좌 침해 정황은 없다고 밝혔습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([The Paypers, Caixa Geral de Depósitos suspends app after cyberattack (2026.12)](https://thepaypers.com/fraud-and-fincrime/news/caixa-geral-de-depositos-suspends-app-after-cyberattack))
- 찾아본 곳: The Paypers.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 외부에 열린 관리 화면과 원격접속을 줄이고, 망 분리 차단 절차를 점검합니다.
- **대체 창구:** 온라인 서비스가 멈췄을 때 쓸 임시 신청·결제 창구와 기한 연장 기준을 미리 정합니다.
- **차단 기준 사전 합의:** 온라인 뱅킹을 언제 내리고 언제 다시 여는지 기준과 승인자를 미리 정해 판단 시간을 줄입니다.

## 참고 자료

- The Paypers, Caixa Geral de Depósitos suspends app after cyberattack (2026.12.21): https://thepaypers.com/fraud-and-fincrime/news/caixa-geral-de-depositos-suspends-app-after-cyberattack

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
