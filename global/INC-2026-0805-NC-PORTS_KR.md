# [사고 기록] 노스캐롤라이나 항만청 (미국)

> 한 줄 요약: 윌밍턴·모어헤드시티·샬럿 3개 항만 수작업 운영. IT 시스템 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0805-NC-PORTS |
| 대상 | 노스캐롤라이나 항만청 (미국) |
| 구분 | 해외 |
| 발생일 | 8.4 |
| 공개일 | 8.5 |
| 유형 | 서비스 중단 |
| 피해 | 윌밍턴·모어헤드시티·샬럿 3개 항만 수작업 운영 |
| 원인 | IT 시스템 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 8월 4일 밤 노스캐롤라이나 항만청 IT 시스템이 공격받아 3개 항만 시설 운영이 차질을 빚었고, 게이트 처리를 수작업으로 돌렸습니다 [공식]. 민감 데이터 유출 징후는 없다고 했습니다.

## 2. 공격 기법

- 공격 발견 뒤 사이버보안 비상계획을 가동하고 주 교통부·IT부, 미 해안경비대와 공조했습니다. [공식] ([WECT, Cyberattack disrupts operations at NC Ports in Wilmington, Morehead City and Charlotte (2026.08)](https://www.wect.com/2026/08/05/cyberattack-disrupts-operations-nc-ports-wilmington-morehead-city-charlotte/))
- 윌밍턴 항은 개장을 늦추고 게이트를 수작업으로 처리했으며, 침해는 차단됐지만 복구 일정은 내놓지 않았습니다. [공식] ([WECT, Cyberattack disrupts operations at NC Ports in Wilmington, Morehead City and Charlotte (2026.08)](https://www.wect.com/2026/08/05/cyberattack-disrupts-operations-nc-ports-wilmington-morehead-city-charlotte/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: WECT 보도(항만청 대변인 발표 인용).

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 접속 장비(VPN·원격접속)와 관리자 계정을 먼저 점검합니다.
- **가용성:** 게이트·화물 처리의 수작업 전환 절차와 IT·운영망 분리 상태를 훈련으로 확인합니다.

## 참고 자료

- WECT, Cyberattack disrupts operations at NC Ports in Wilmington, Morehead City and Charlotte (2026.08.05): https://www.wect.com/2026/08/05/cyberattack-disrupts-operations-nc-ports-wilmington-morehead-city-charlotte/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
