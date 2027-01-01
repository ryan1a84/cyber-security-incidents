# [사고 기록] Nutex Health (병원 운영사, 미국)

> 한 줄 요약: 12개 주 28개 시설 운영 병원사 서버에서 정보 반출. SEC 공시, 환자 정보 포함 여부 조사 중.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0824-NUTEX-HEALTH |
| 대상 | Nutex Health (병원 운영사, 미국) |
| 구분 | 해외 |
| 발생일 |  |
| 공개일 | 8.24 |
| 유형 | 랜섬웨어 |
| 피해 | 서버 정보 무단 접근·반출, 항목 조사 중 |
| 원인 | 외부 침입, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Nutex Health는 SEC 공시로 회사 서버 정보 일부가 제3자에게 접근·반출됐다고 밝혔습니다 [공식].
- 8월 24일 기준 운영·재무 보고 시스템에 중대한 영향은 없다고 했습니다 [공식].

## 2. 공격 기법

- 침입을 탐지해 대응 계획을 가동하고 외부 포렌식 업체를 불러 활동을 차단했으며 수사기관에 알렸습니다. [공식] ([BleepingComputer, Nutex Health 사이버공격으로 데이터 탈취 (2026.8)](https://www.bleepingcomputer.com/news/security/hospital-operator-nutex-health-says-data-stolen-in-cyberattack/))
- 환자·직원·의료진·재무 정보·지식재산 중 무엇이 나갔는지는 아직 확인 중입니다. [공식] ([BleepingComputer, Nutex Health 사이버공격으로 데이터 탈취 (2026.8)](https://www.bleepingcomputer.com/news/security/hospital-operator-nutex-health-says-data-stolen-in-cyberattack/))
- Comparitech는 The Gentlemen 랜섬웨어 피해로 집계했습니다. [보도] ([Comparitech, 2026년 8월 랜섬웨어 정리 (2026.8)](https://www.comparitech.com/news/ransomware-roundup-august-2026/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: BleepingComputer(SEC 공시 인용), Comparitech 8월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 병원 운영사는 원격 접속 장비와 관리자 계정, 서버 대량 반출 경로를 먼저 점검합니다.
- **피해 줄이기:** 환자 정보 서버와 사무 서버를 분리해 반출 범위를 빨리 확정할 수 있게 합니다.

## 참고 자료

- BleepingComputer, Hospital operator Nutex Health says data stolen in cyberattack (2026.8.25): https://www.bleepingcomputer.com/news/security/hospital-operator-nutex-health-says-data-stolen-in-cyberattack/
- Comparitech, Ransomware roundup: August 2026 (2026.8 집계): https://www.comparitech.com/news/ransomware-roundup-august-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
