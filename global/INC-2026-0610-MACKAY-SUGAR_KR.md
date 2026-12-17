# [사고 기록] 맥케이 슈가 (Mackay Sugar, 호주)

> 한 줄 요약: 랜섬웨어로 제당공장 2곳 가동 중단, 사탕수수 수확 보류. The Gentlemen이 범행 주장.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0610-MACKAY-SUGAR |
| 대상 | 맥케이 슈가 (Mackay Sugar, 호주) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 6.10 |
| 유형 | 랜섬웨어 |
| 피해 | 제당공장 2곳 중단, 원료 공급·물류 시스템 마비 |
| 원인 | 랜섬웨어 감염, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 호주 2위 제당업체 맥케이 슈가가 6월 10일 사이버 보안 사고로 일부 운영이 멈췄다고 발표했습니다 [공식].
- 퀸즐랜드 공장 3곳 중 2곳이 영향을 받았고, 수확 철에 농가에 수확 중단을 요청했습니다 [보도].
- 6월 15일 랜섬웨어 조직 The Gentlemen이 유출 사이트에 회사를 올렸습니다 [주장].

## 2. 공격 기법

- 회사는 6월 12일 "일부 운영은 통제된 방식으로 재개했지만 원료(사탕수수) 공급·물류 핵심 시스템은 복구 중"이라고 밝혔습니다. [공식] ([SecurityWeek, Ransomware attack shuts down mills of Australia's second-largest sugar producer (2026.6)](https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/))
- 한 공장에서 사고 전 수확분만 수작업으로 압착을 재개했고, 새 원료는 받지 않았습니다. [보도] ([SecurityWeek, Ransomware attack shuts down mills of Australia's second-largest sugar producer (2026.6)](https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/))
- The Gentlemen(마이크로소프트 명칭 Storm-2697)이 범행을 주장했지만 데이터는 아직 공개하지 않았습니다. 제어(OT) 시스템까지 닿았는지는 불분명합니다. [보도] ([SecurityWeek, Ransomware attack shuts down mills of Australia's second-largest sugar producer (2026.6)](https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: SecurityWeek(회사 공지 6.10·6.12·6.15 인용), ABC·Cyber Daily 검색 결과.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 원격 접속 장비와 IT 관리자 계정부터 점검합니다.
- **수작업 전환:** 원료 입고·물류가 IT 시스템에 묶여 있으면 공장이 멈춥니다. 성수기에 대비한 수작업 절차를 미리 훈련합니다.
- **IT·OT 분리:** 업무망 감염이 제어망으로 번지지 않게 경계 구간을 따로 둡니다.

## 참고 자료

- SecurityWeek, Ransomware attack shuts down mills of Australia's second-largest sugar producer (2026.6.15): https://www.securityweek.com/ransomware-attack-shuts-down-mills-of-australias-second-largest-sugar-producer/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
