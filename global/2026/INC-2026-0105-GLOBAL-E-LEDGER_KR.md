# [사고 기록] Global-e 경유 Ledger 등 (이스라엘)

> 한 줄 요약: 결제 대행사 Global-e 클라우드 침해로 Ledger 등 여러 브랜드 구매자 정보 노출.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0105-GLOBAL-E-LEDGER |
| 대상 | Global-e 경유 Ledger 등 (이스라엘) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 1.5 |
| 유형 | 공급망 |
| 피해 | Ledger 등 여러 브랜드 구매자 이름·연락처 노출 |
| 원인 | 결제 대행사(Merchant of Record) 클라우드 침해 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 해외 판매 결제를 대행하는 이스라엘 Global-e의 클라우드 시스템이 뚫려, 하드웨어 지갑 업체 Ledger 등 여러 브랜드 구매자의 주문 정보가 노출됐습니다 [공식]. 피해 인원은 공개되지 않았습니다.

## 2. 공격 기법

- Global-e는 자사 클라우드 환경에서 위협 활동을 확인하고 해당 시스템을 바로 격리했다고 밝혔습니다. [공식] ([BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1)](https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/))
- 이 시스템엔 여러 브랜드의 구매자 주문 데이터가 있었고, Ledger는 자사만의 피해가 아니라고 했습니다. [보도] ([BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1)](https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/))
- Ledger 구매자는 이름·연락처가 노출됐고, 결제·계정 정보와 복구 문구(시드)는 무관하다고 했습니다. [공식] ([BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1)](https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/))
- Global-e가 어떻게 뚫렸는지는 공개되지 않았고, Ledger는 노출 정보를 노린 피싱을 조심하라고 당부했습니다. [보도] ([BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1)](https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/))

## 3. 재발 방지 점검 포인트

- **결제 대행사 점검:** 고객 데이터를 맡긴 결제·주문 대행사의 클라우드 접근 통제와 침해 통지 기한을 계약에 넣습니다.
- **전달 데이터 최소화:** 대행사로 넘기는 주문 정보는 배송·결제에 필요한 항목만 보냅니다.
- **피싱 대비:** 유출 고객 대상 사칭 메일·문자 경보를 바로 내보냅니다.

## 참고 자료

- BleepingComputer, Ledger customers impacted by third-party Global-e data breach (2026.1): https://www.bleepingcomputer.com/news/security/ledger-customers-impacted-by-third-party-global-e-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
