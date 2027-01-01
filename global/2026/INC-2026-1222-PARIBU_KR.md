# [사고 기록] Paribu (가상자산 거래소, 튀르키예)

> 한 줄 요약: 핫월렛에서 약 1,360만 달러 유출, 회사가 전액 보전. 핫월렛 무단 출금 39건, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1222-PARIBU |
| 대상 | Paribu (가상자산 거래소, 튀르키예) |
| 구분 | 해외 |
| 발생일 | 12.22 |
| 공개일 | 12.22 |
| 유형 | 가상자산 탈취 |
| 피해 | 핫월렛에서 약 1,360만 달러 유출, 회사가 전액 보전 |
| 원인 | 핫월렛 무단 출금 39건, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 튀르키예 가상자산 거래소 파리부의 핫월렛에서 12월 22일 밤 10시 24분부터 12분 동안 39건의 거래로 약 1,360만 달러가 빠져나갔습니다. [보도]
- 회사는 자산 대부분이 콜드월렛에 있어 고객 자산은 안전하고 손실은 모두 회사가 부담한다고 밝혔습니다. 입출금을 멈췄다가 23일부터 차례로 재개했습니다. [보도]

## 2. 공격 기법

- 회사는 누적 출금액이 기준을 넘자 자체 정책 엔진이 추가 출금 요청을 막았다고 설명했습니다. [보도] ([Türkiye Today, Turkish crypto exchange Paribu reports hot wallet breach (2026.12)](https://www.turkiyetoday.com/business/turkish-crypto-exchange-paribu-reports-15m-hot-wallet-breach-3235092))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Türkiye Today, Turkish crypto exchange Paribu reports hot wallet breach (2026.12)](https://www.turkiyetoday.com/business/turkish-crypto-exchange-paribu-reports-15m-hot-wallet-breach-3235092))
- 찾아본 곳: Türkiye Today, SlowMist 사고 목록.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원인이 나오기 전까지 핫월렛 서명 키를 새로 만들고 서명 요청 시스템의 접근 기록을 점검합니다.
- **시간당 출금 한도:** 짧은 시간에 여러 체인으로 나가는 출금은 금액이 작아도 합산해 자동 정지하도록 기준을 낮춥니다.

## 참고 자료

- Türkiye Today, Turkish crypto exchange Paribu reports hot wallet breach (2026.12.23): https://www.turkiyetoday.com/business/turkish-crypto-exchange-paribu-reports-15m-hot-wallet-breach-3235092
- ForkLog, Crypto Exchange Paribu to Compensate Clients After Hack (2026.12.23): https://forklog.com/en/crypto-exchange-paribu-to-compensate-clients-after-hack

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
