# [사고 기록] 일본교통 (Nihon Kotsu, 일본)

> 한 줄 요약: 일본 최대 택시회사 배차·예약 시스템 중단. 악성코드 감염, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0713-NIHON-KOTSU |
| 대상 | 일본교통 (Nihon Kotsu, 일본) |
| 구분 | 해외 |
| 발생일 | 7.11 |
| 공개일 | 7.13 |
| 유형 | 서비스 중단 |
| 피해 | 배차·예약 시스템 중단, 임산부 택시 운영 정지 |
| 원인 | 외부 불법 접근(악성코드 감염), 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 일본 최대 택시·하이어 업체 일본교통이 7월 11일(토) 새벽 내부 시스템에 외부 불법 접근(악성코드 감염)을 확인했다고 공지했습니다 [공식].
- 하이어·웹 예약·예약 관리·전화 배차와 일부 내부 시스템을 끊었고, 도쿄·요코하마 등에서 임산부 전용 택시 운영을 멈췄습니다.
- 7월 15일 AiLock 랜섬웨어 조직이 범행을 주장하며 데이터 공개를 예고했습니다 [주장].

## 2. 공격 기법

- 내부 시스템에 외부 불법 접근(악성코드 감염)을 확인하고 시스템을 분리했으며 외부 전문가를 불렀습니다. [공식] ([BleepingComputer, Japan's largest taxi operator shuts systems after cyberattack (2026.07)](https://www.bleepingcomputer.com/news/security/japans-largest-taxi-operator-shuts-systems-after-cyberattack/))
- 7월 13일 기준 전화 배차 시스템이 복구되지 않았습니다. 정보 유출은 조사 중이라고 했습니다. [보도] ([BleepingComputer, Japan's largest taxi operator shuts systems after cyberattack (2026.07)](https://www.bleepingcomputer.com/news/security/japans-largest-taxi-operator-shuts-systems-after-cyberattack/))
- AiLock 조직이 범행을 주장했습니다. [주장] ([Comparitech, Ransomware roundup: July 2026 (2026.08)](https://www.comparitech.com/news/ransomware-roundup-july-2026/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: BleepingComputer, Comparitech 7월 랜섬웨어 정리. [보도] ([BleepingComputer, Japan's largest taxi operator shuts systems after cyberattack (2026.07)](https://www.bleepingcomputer.com/news/security/japans-largest-taxi-operator-shuts-systems-after-cyberattack/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부에서 접근 가능한 VPN·원격 접속 장비 패치와 관리 계정 MFA부터 확인합니다.
- **핵심 서비스:** 배차처럼 끊기면 바로 고객이 멈추는 시스템은 업무망과 분리하고 수동 전환 절차를 둡니다.

## 참고 자료

- BleepingComputer, 일본 최대 택시회사 사이버 공격으로 시스템 차단 (2026.7.13, 7.15 갱신): https://www.bleepingcomputer.com/news/security/japans-largest-taxi-operator-shuts-systems-after-cyberattack/
- Comparitech, Ransomware roundup: July 2026 (2026.8.5): https://www.comparitech.com/news/ransomware-roundup-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
