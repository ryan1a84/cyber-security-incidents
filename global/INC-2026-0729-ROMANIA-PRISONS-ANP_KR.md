# [사고 기록] 루마니아 교정청 (ANP, 루마니아)

> 한 줄 요약: 교정 당국 랜섬웨어로 PC·서버 다수 감염. 웹사이트·VPN·면회 예약 중단, 수용자 이송 멈춤.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0729-ROMANIA-PRISONS-ANP |
| 대상 | 루마니아 교정청 (ANP, 루마니아) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.29 |
| 유형 | 랜섬웨어 |
| 피해 | 웹사이트·VPN·면회 예약 중단, 수용자 이송 중단 |
| 원인 | 랜섬웨어, 침투 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 루마니아 교정청(ANP)이 랜섬웨어 공격을 받아 여러 디지털 서비스를 예방 차원에서 내렸다고 7월 29일 밝혔습니다 [공식].
- 루마니아는 같은 달 지적·등기청(ANCPI)도 랜섬웨어 피해를 입었습니다.

## 2. 공격 기법

- 공격으로 여러 업무용 PC와 서버가 감염됐고, 영향받은 장비는 물리적으로 격리했습니다. [공식] ([Romania Journal, Romania's prison authority hit by ransomware cyberattack (2026.07)](https://www.romaniajournal.ro/society-people/law-crime/romanias-prison-authority-hit-by-ransomware-cyberattack/))
- 웹사이트, IMS Web, 면회 예약 포털, 교정시설 간 VPN, 수용자 전화망을 멈췄고 수용자 이송도 사안별 예외 외엔 중단했습니다. [공식] ([Romania Journal, Romania's prison authority hit by ransomware cyberattack (2026.07)](https://www.romaniajournal.ro/society-people/law-crime/romanias-prison-authority-hit-by-ransomware-cyberattack/))
- 공격 출처와 데이터 유출 여부는 공개되지 않았습니다. [보도] ([Romania Journal, Romania's prison authority hit by ransomware cyberattack (2026.07)](https://www.romaniajournal.ro/society-people/law-crime/romanias-prison-authority-hit-by-ransomware-cyberattack/))
- 찾아본 곳: Romania Journal, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 시설 간 VPN 장비 패치와 원격 접속 계정부터 점검합니다.
- **망 분리:** 시설 간 VPN으로 감염이 번지지 않게 시설별로 접근 범위를 나눕니다.

## 참고 자료

- Romania Journal, Romania's prison authority hit by ransomware cyberattack (2026.7.29): https://www.romaniajournal.ro/society-people/law-crime/romanias-prison-authority-hit-by-ransomware-cyberattack/
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
