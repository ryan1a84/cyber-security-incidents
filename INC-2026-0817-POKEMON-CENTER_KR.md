# [사고 기록] 포켓몬센터 영국·독일 온라인 스토어 (CEVA Logistics 경유, 영국·독일)

> 한 줄 요약: 물류 위탁사 CEVA 침해로 포켓몬센터 영국·독일 주문 고객 정보 유출, 일부 주문 취소.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0817-POKEMON-CENTER |
| 대상 | 포켓몬센터 영국·독일 온라인 스토어 (CEVA Logistics 경유, 영국·독일) |
| 구분 | 해외 게임사 |
| 발생일 | 7.30 |
| 공개일 | 8.17 |
| 유형 | 공급망 |
| 피해 | 영국·독일 고객 이름·주소·전화·이메일·주문 내역, 일부 주문 취소 |
| 원인 | 물류 위탁사 CEVA Logistics 침해 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 포켓몬센터는 영국·독일 주문 배송을 맡은 CEVA Logistics가 7월 30일부터 사이버 공격을 받았다고 고객에게 알렸습니다 [공식].
- 같은 CEVA 사고로 Valve(Steam 하드웨어), bol 등 유럽 유통사도 피해를 봤습니다 [보도].
- 30주년 컬렉션 등 일부 주문이 취소됐고, 영국 사이트는 배송 지연을 안내했습니다 [보도].

## 2. 공격 기법

- CEVA는 7월 29일~8월 1일 침해를 당했고, 포켓몬센터 통지문은 공격 시작을 7월 30일로 적었습니다. [보도] ([BleepingComputer, 포켓몬센터 고객 정보 노출·일부 주문 취소 (2026.8)](https://www.bleepingcomputer.com/news/security/pokemon-center-data-breach-exposes-customer-info-cancels-some-orders/))
- 유출 항목은 이름·우편 주소·전화번호·이메일과 PokemonCenter.com 주문 내용입니다. CEVA는 카드 정보에 접근할 수 없었다고 했습니다. [공식] ([BleepingComputer, 포켓몬센터 고객 정보 노출·일부 주문 취소 (2026.8)](https://www.bleepingcomputer.com/news/security/pokemon-center-data-breach-exposes-customer-info-cancels-some-orders/))
- CEVA 침투 경로는 공개되지 않았습니다. [보도] ([BleepingComputer, 포켓몬센터 고객 정보 노출·일부 주문 취소 (2026.8)](https://www.bleepingcomputer.com/news/security/pokemon-center-data-breach-exposes-customer-info-cancels-some-orders/))

## 3. 재발 방지 점검 포인트

- **물류 위탁:** 굿즈 판매 물류사에 넘기는 고객 정보는 배송에 필요한 항목만 주고, 위탁사 사고 통보 시한을 계약에 넣습니다.
- **피해 줄이기:** 한정판 주문처럼 노림수가 큰 주문 고객에겐 배송·환불 사칭 피싱 경고를 함께 보냅니다.

## 참고 자료

- BleepingComputer, Pokémon Center data breach exposes customer info, cancels some orders (2026.8.17): https://www.bleepingcomputer.com/news/security/pokemon-center-data-breach-exposes-customer-info-cancels-some-orders/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
