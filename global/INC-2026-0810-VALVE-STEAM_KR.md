# [사고 기록] Valve (Steam 하드웨어 유럽 구매자, 미국)

> 한 줄 요약: 유럽 Steam 하드웨어 구매자 이름·주소·연락처 노출. 배송 위탁사 CEVA Logistics 서버 침해.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0810-VALVE-STEAM |
| 대상 | Valve (Steam 하드웨어 유럽 구매자, 미국) |
| 구분 | 해외 게임사 |
| 발생일 | 7.29~8.1 |
| 공개일 | 8.10 |
| 유형 | 공급망 |
| 피해 | 유럽 Steam 하드웨어 구매자 이름·주소·연락처 노출 |
| 원인 | 배송 위탁사 CEVA Logistics 서버 침해 |
| 피해 규모 | 작음 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Valve가 유럽 Steam 하드웨어(Steam Deck 등) 구매자에게 배송 위탁사 CEVA Logistics 침해로 정보가 노출됐을 수 있다고 통지했습니다 [공식]. 결제 정보·비밀번호·Steam Guard는 영향이 없다고 했고, 피해 인원은 밝히지 않았습니다.

## 2. 공격 기법

- 공격자는 7월 29일~8월 1일 CEVA 서버에 접근했고, Valve는 8월 7일 침해 가능성을 알게 됐습니다. [공식] ([BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08)](https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/))
- CEVA는 배송용 정보를 Valve에서 받아 주문 후 최대 90일 보관하며, 노출 항목은 이름·주소·전화·이메일·주문 제품 종류와 가격입니다. [공식] ([BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08)](https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/))
- Valve는 각국 개인정보 감독기관에 신고했고, Steam·Valve·택배사를 사칭한 피싱을 경고했습니다. [공식] ([BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08)](https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/))
- 같은 CEVA 침해로 bol·De Bijenkorf 등 유럽 유통사도 피해를 봤습니다. [보도] ([The Register, Cyberattack on logistics giant CEVA delivers customer data into the wrong hands (2026.08)](https://www.theregister.com/cyber-crime/2026/08/11/cyberattack-on-logistics-giant-ceva-delivers-customer-data-into-the-wrong-hands/5286229))

## 3. 재발 방지 점검 포인트

- **배송 위탁사:** 물류사에 넘기는 주문 정보 항목과 보관 기간(90일)을 줄이고, 배송 완료 뒤 삭제를 계약으로 확인합니다.
- **사칭 대응:** 하드웨어 구매자 대상 Steam·택배 사칭 피싱 경고를 먼저 내고, 공식 공지 채널을 하나로 정합니다.

## 참고 자료

- BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08.10): https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/
- The Register, Cyberattack on logistics giant CEVA delivers customer data into the wrong hands (2026.08.11): https://www.theregister.com/cyber-crime/2026/08/11/cyberattack-on-logistics-giant-ceva-delivers-customer-data-into-the-wrong-hands/5286229

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장 게임 표
