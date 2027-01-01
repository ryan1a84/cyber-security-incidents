# [사고 기록] 라자스탄 주정부 웹사이트 (인도)

> 한 줄 요약: 정부 사이트 121곳 중단, 부동산 등기·전자 신고 차질. 랜섬웨어 위협 탐지 후 예방 차단, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1224-RAJASTHAN-GOVERNMENT |
| 대상 | 라자스탄 주정부 웹사이트 (인도) |
| 구분 | 해외 |
| 발생일 | 12.24 탐지 |
| 공개일 | 12.24 |
| 유형 | 서비스 중단 |
| 피해 | 정부 사이트 121곳 중단, 부동산 등기·전자 신고 차질 |
| 원인 | 랜섬웨어 위협 탐지 후 예방 차단, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 인도 라자스탄 주정부가 12.24 랜섬웨어 위협을 탐지하고 주 데이터센터 시스템을 예방 차원에서 내렸습니다. 부처 58곳, 산하기관 28곳, 41개 지구 등 사이트 121곳이 멈췄습니다. [보도]
- 부동산 등기와 전자 신고가 막혔습니다. 12.26 오전에도 다수가 중단 상태였고, 보안 점검을 마친 사이트부터 차례로 열고 있습니다. [보도]
- 주정부는 공격 시도를 초기에 막았고 데이터 유출은 없다고 밝혔습니다. 실제 암호화 피해는 확인되지 않았습니다. [보도]

## 2. 공격 기법

- 주정부는 세계적으로 Microsoft 기반 플랫폼을 노린 랜섬웨어 우려가 커져 차단했다고 설명했습니다. [보도] ([The Week, Rajasthan govt websites still offline after Microsoft ransomware scare (2026.12)](https://www.theweek.in/news/sci-tech/2026/12/26/rajasthan-government-websites-offline-microsoft.html))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([The Week, Rajasthan govt websites still offline after Microsoft ransomware scare (2026.12)](https://www.theweek.in/news/sci-tech/2026/12/26/rajasthan-government-websites-offline-microsoft.html))
- 찾아본 곳: The Hawk, The Week.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 외부에 열린 Microsoft 서버의 긴급 패치와 웹셸 점검부터 합니다.
- **차단 범위 분리:** 한 데이터센터에 모인 부처 사이트를 구역별로 나눠, 위협이 생겨도 전체를 끄지 않게 합니다.
- **대체 창구:** 등기·신고처럼 기한이 있는 업무는 임시 창구와 기한 연장 기준을 미리 정합니다.

## 참고 자료

- The Hawk, Rajasthan cyberattack: 121 websites of state govt down for second day (2026.12.25): https://www.thehawk.in/news/states-and-uts/rajasthan/rajasthan-cyberattack-121-websites-of-state-govt-down-for-second-day-minister-terms-hacking-major-conspiracy
- The Week, Rajasthan govt websites still offline after Microsoft ransomware scare (2026.12.26): https://www.theweek.in/news/sci-tech/2026/12/26/rajasthan-government-websites-offline-microsoft.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
