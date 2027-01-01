# [사고 기록] 보스턴 사이언티픽 (의료기기, 미국)

> 한 줄 요약: 전 세계 주문 처리·출하 중단, 실적 전망 하향. IT 시스템 침해, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0826-BOSTON-SCIENTIFIC |
| 대상 | 보스턴 사이언티픽 (의료기기, 미국) |
| 구분 | 해외 |
| 발생일 | 8.25 |
| 공개일 | 8.26 |
| 유형 | 서비스 중단 |
| 피해 | 전 세계 주문 처리·출하 중단, 실적 전망 하향 |
| 원인 | IT 시스템 침해, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 의료기기 업체 보스턴 사이언티픽이 8월 25일 사이버 사고로 전 세계 주문 처리·출하가 멈췄다고 SEC 8-K로 공시했습니다 [공식]. 9월 8일 추가 공시에서 3분기·연간 실적 전망을 못 맞출 것이라고 했습니다.

## 2. 공격 기법

- 8월 25일 탐지 뒤 대응 절차를 가동하고 외부 전문업체를 불렀으며, 일부 시스템·업무 앱 접근이 막혀 주문 처리·출하가 중단됐습니다. [공식] ([StockTitan(SEC 8-K 요약), Boston Scientific hit by cyber incident disrupting orders (2026.08)](https://www.stocktitan.net/sec-filings/BSX/8-k-boston-scientific-corp-reports-material-event-b8ae29e2989d.html))
- 아일랜드 코크 공장 직원이 귀가 조치될 만큼 생산에도 영향이 있었고, 9월 8일 8-K에서 실적 영향이 중대하다고 밝혔습니다. [보도] ([HIPAA Journal, Boston Scientific Unlikely to Meet 2026 Sales and Profit Forecast Due to Cyberattack (2026.09)](https://www.hipaajournal.com/boston-scientific-cyberattack/))
- 랜섬웨어 여부·데이터 반출·침투 경로는 공개하지 않았고, 범행 주장 그룹도 없었습니다. [보도] ([HIPAA Journal, Boston Scientific Unlikely to Meet 2026 Sales and Profit Forecast Due to Cyberattack (2026.09)](https://www.hipaajournal.com/boston-scientific-cyberattack/))
- 찾아본 곳: SEC 8-K(StockTitan 요약), HIPAA Journal.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 접속 장비와 관리자 계정, 중앙 IT와 공장·물류 시스템 사이 신뢰 관계부터 점검합니다.
- **가용성:** 주문·출하 시스템을 중앙 IT와 끊고도 돌릴 수 있는 수작업·대체 절차와 복구 순서를 미리 정합니다.

## 참고 자료

- StockTitan(SEC 8-K 요약), Boston Scientific hit by cyber incident disrupting orders (2026.08.26): https://www.stocktitan.net/sec-filings/BSX/8-k-boston-scientific-corp-reports-material-event-b8ae29e2989d.html
- HIPAA Journal, Boston Scientific Unlikely to Meet 2026 Sales and Profit Forecast Due to Cyberattack (2026.09): https://www.hipaajournal.com/boston-scientific-cyberattack/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
