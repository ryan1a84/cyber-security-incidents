# [사고 기록] Munich Re (ERGO·MEAG) (독일)

> 한 줄 요약: 그룹 외부 노출 시스템 전 세계 차단, ERGO·DKV 사이트 중단. 여러 계열사 대상 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1207-MUNICH-RE |
| 대상 | Munich Re (ERGO·MEAG) (독일) |
| 구분 | 해외 |
| 발생일 | 12.7 직전 주 |
| 공개일 | 12.7 |
| 유형 | 서비스 중단 |
| 피해 | 그룹 외부 노출 시스템 전 세계 차단, ERGO·DKV 사이트 중단 |
| 원인 | 여러 계열사 대상 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 재보험사 Munich Re가 지난주 여러 계열사에서 공격을 탐지해 외부 노출 시스템을 전 세계에서 내렸다고 밝혔습니다 [공식].
- Munich Re, ERGO, MEAG가 영향을 받았고 ERGO는 30개국 약 3,500만 고객을 둔 회사입니다 [보도].

## 2. 공격 기법

- 회사는 지난주 여러 그룹사에 대한 사이버 공격을 탐지·대응했고, 예방 차원에서 인터넷 노출 시스템을 모두 내렸다고 밝혔습니다. [공식] ([TechRadar, Insurance giant Munich Re faces disruptive attack, shuts down all internet-facing systems (2026.12)](https://www.techradar.com/pro/security/munich-re-faces-disruptive-attack-shuts-down-all-internet-facing-systems))
- 서비스는 업무 중요도 순으로 단계적으로 복구하고 있습니다. [공식] ([TechRadar, Insurance giant Munich Re faces disruptive attack, shuts down all internet-facing systems (2026.12)](https://www.techradar.com/pro/security/munich-re-faces-disruptive-attack-shuts-down-all-internet-facing-systems))
- 공격 유형은 밝히지 않았고 랜섬웨어 여부도 확인되지 않았습니다. 찾아본 곳: TechRadar, 보안 매체 검색. [보도] ([TechRadar, Insurance giant Munich Re faces disruptive attack, shuts down all internet-facing systems (2026.12)](https://www.techradar.com/pro/security/munich-re-faces-disruptive-attack-shuts-down-all-internet-facing-systems))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 계열사마다 다른 외부 노출 장비와 원격 접속 계정을 하나의 목록으로 관리합니다.
- **차단 계획:** 외부 노출 시스템을 한꺼번에 내릴 때 고객 응대를 이어갈 대체 창구를 미리 정합니다.

## 참고 자료

- TechRadar, Insurance giant Munich Re faces disruptive attack, shuts down all internet-facing systems (2026.12.9): https://www.techradar.com/pro/security/munich-re-faces-disruptive-attack-shuts-down-all-internet-facing-systems

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
