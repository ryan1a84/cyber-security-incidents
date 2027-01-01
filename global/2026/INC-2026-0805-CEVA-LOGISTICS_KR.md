# [사고 기록] CEVA Logistics 경유 유럽 유통사 (bol·De Bijenkorf·Valve 등, 네덜란드 등)

> 한 줄 요약: 유럽 창고 8곳 차질, 여러 고객사 주문·고객 정보 노출. 물류사 주문 처리 시스템 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0805-CEVA-LOGISTICS |
| 대상 | CEVA Logistics 경유 유럽 유통사 (bol·De Bijenkorf·Valve 등, 네덜란드 등) |
| 구분 | 해외 |
| 발생일 | 7.29~8.1 |
| 공개일 | 8.5 |
| 유형 | 공급망 |
| 피해 | 유럽 창고 8곳 차질, 여러 고객사 주문·고객 정보 노출 |
| 원인 | 물류사 주문 처리 시스템 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- CMA CGM 자회사 CEVA Logistics 시스템이 7월 29일~8월 1일 뚫려 유럽 창고 8곳 운영이 흔들렸습니다 [보도]. bol·De Bijenkorf·Valve 등 고객사가 주문 지연·고객 정보 노출을 따로 공지했습니다 [공식].

## 2. 공격 기법

- bol은 8월 1일 통보를 받았고, 한 풀필먼트 센터(Veerweg)의 주문을 처리하던 CEVA 시스템 2개가 침해됐다고 밝혔습니다. bol 시스템은 영향이 없었습니다. [공식] ([bol, Security incident at a logistics warehousing partner of bol (2026.08)](https://partnerplatform.bol.com/en/nadp/security-incident-logistics-partner-of-bol))
- bol은 CEVA와 데이터 교환을 멈추고 해당 창고 재고를 판매 중단했으며, 8월 20일에야 단계적으로 재개했습니다. [공식] ([bol, Security incident at a logistics warehousing partner of bol (2026.08)](https://partnerplatform.bol.com/en/nadp/security-incident-logistics-partner-of-bol))
- 공격 기간은 7월 29일~8월 1일이며, Valve·bol·De Bijenkorf·ING·Ajax·Ace & Tate가 영향을 받았다고 보도됐습니다. [보도] ([The Register, Cyberattack on logistics giant CEVA delivers customer data into the wrong hands (2026.08)](https://www.theregister.com/cyber-crime/2026/08/11/cyberattack-on-logistics-giant-ceva-delivers-customer-data-into-the-wrong-hands/5286229))
- 침투 방법·취약점 종류는 미공개(CEVA 공식 설명 없음).
- 찾아본 곳: bol 파트너 공지, The Register, BleepingComputer(Valve 공지).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 여러 화주 주문이 모이는 물류 시스템의 외부 접속 경로와 계정부터 점검합니다.
- **화주사:** 물류사에 넘기는 고객 정보를 배송에 필요한 항목으로 줄이고, 사고 시 데이터 교환을 끊고 대체 창고로 돌리는 절차를 둡니다.

## 참고 자료

- bol, Security incident at a logistics warehousing partner of bol (2026.08.05): https://partnerplatform.bol.com/en/nadp/security-incident-logistics-partner-of-bol
- The Register, Cyberattack on logistics giant CEVA delivers customer data into the wrong hands (2026.08.11): https://www.theregister.com/cyber-crime/2026/08/11/cyberattack-on-logistics-giant-ceva-delivers-customer-data-into-the-wrong-hands/5286229
- BleepingComputer, Valve notifies Steam hardware customers of a data breach (2026.08.10): https://www.bleepingcomputer.com/news/security/valve-notifies-steam-hardware-customers-of-a-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
