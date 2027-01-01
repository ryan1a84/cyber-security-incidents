# [사고 기록] Polymarket (예측시장, 외부 스크립트 DebugBear 경유, 미국)

> 한 줄 요약: 사이트에 심은 외부 성능 측정 스크립트가 변조돼 로그인한 이용자 포지션을 팔고 토큰을 빼감. 약 257만 달러 추적.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1029-POLYMARKET-DEBUGBEAR |
| 대상 | Polymarket (예측시장, 외부 스크립트 DebugBear 경유, 미국) |
| 구분 | 해외 |
| 발생일 | 10.29 |
| 공개일 | 10.29 |
| 유형 | 공급망 |
| 피해 | 이용자 계정 자금 약 257만 달러 유출, 거래 일시 중단 |
| 원인 | 외부 성능 측정 스크립트 변조로 로그인 세션 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Polymarket이 10월 29일 외부 공급업체 침해로 거래소를 취소 전용 모드로 돌리고 거래를 잠시 멈췄습니다 [공식].
- 약 1시간 뒤 재개했고, 피해 이용자 전액 보상을 약속했습니다 [공식].
- BleepingComputer는 공격자 지갑에서 약 257만 달러어치 POL이 옮겨진 것을 추적했습니다 [보도].

## 2. 공격 기법

- 악성 스크립트는 웹 성능 측정 서비스 DebugBear의 하위 도메인에서 배포됐고, DebugBear는 침해를 확인하고 고객에게 RUM 코드 제거를 권고했습니다. [보도] ([BleepingComputer, Polymarket halts trading after crypto-draining script breach, $2.5M traced (2026.10.29)](https://bleepingcomputer.com/news/security/polymarket-halts-trading-after-crypto-draining-script-breach-25m-traced))
- 스크립트는 방문자가 로그인 상태인지 확인한 뒤 기존 거래 세션으로 포지션을 팔거나 토큰을 공격자 지갑으로 옮겼습니다. [보도] ([BleepingComputer, Polymarket halts trading after crypto-draining script breach, $2.5M traced (2026.10.29)](https://bleepingcomputer.com/news/security/polymarket-halts-trading-after-crypto-draining-script-breach-25m-traced))
- DebugBear가 어떻게 뚫렸는지는 밝혀지지 않았습니다. [보도] ([BleepingComputer, Polymarket halts trading after crypto-draining script breach, $2.5M traced (2026.10.29)](https://bleepingcomputer.com/news/security/polymarket-halts-trading-after-crypto-draining-script-breach-25m-traced))

## 3. 재발 방지 점검 포인트

- **외부 스크립트:** 결제·거래 화면엔 외부 분석·모니터링 스크립트를 싣지 않거나, 버전 고정과 SRI·CSP로 바뀐 스크립트를 막습니다.
- **거래 세션:** 출금·토큰 이전 같은 고위험 동작엔 세션과 별도의 재확인(서명·추가 인증)을 요구합니다.
- **더 일찍 잡기:** 짧은 시간에 여러 계정에서 같은 지갑으로 가는 이전을 자동 차단합니다.

## 참고 자료

- BleepingComputer, Polymarket halts trading after crypto-draining script breach, $2.5M traced (2026.10.29): https://bleepingcomputer.com/news/security/polymarket-halts-trading-after-crypto-draining-script-breach-25m-traced

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
