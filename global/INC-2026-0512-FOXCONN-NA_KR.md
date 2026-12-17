# [사고 기록] 폭스콘 북미 공장 (대만)

> 한 줄 요약: 북미 일부 공장 사이버 공격, 생산 정상화 중. 8TB 탈취 주장, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0512-FOXCONN-NA |
| 대상 | 폭스콘 북미 공장 (대만) |
| 구분 | 해외 |
| 발생일 | 미공개 (5.11 Nitrogen 주장) |
| 공개일 | 5.12 |
| 유형 | 랜섬웨어 |
| 피해 | 북미 일부 공장 피해, 8TB 탈취 주장 |
| 원인 | 침투 경로 미공개, Nitrogen 랜섬웨어 주장 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Nitrogen 랜섬웨어가 5월 11일 유출 사이트에 폭스콘을 올렸고, 폭스콘은 5월 12일 북미 일부 공장이 공격받았다고 확인했습니다 [공식]. 고객사 데이터 유출 여부는 확인하지 않았습니다 [보도].

## 2. 공격 기법

- 폭스콘 대변인은 북미 일부 공장이 공격을 받았고 피해 공장은 정상 생산을 재개하는 중이라고 했습니다. [공식] ([The Register, Foxconn confirms cyberattack after Nitrogen claims Apple, Nvidia data theft (2026.05.12)](https://www.theregister.com/cyber-crime/2026/05/12/foxconn-confirms-cyberattack-after-nitrogen-claims-apple-nvidia-data-theft/5239144))
- Nitrogen은 8TB, 1,100만 개 넘는 파일을 가져갔고 애플·엔비디아·인텔·구글·델 관련 도면·문서가 들어 있다고 주장했습니다. [주장] ([The Register, Foxconn confirms cyberattack after Nitrogen claims Apple, Nvidia data theft (2026.05.12)](https://www.theregister.com/cyber-crime/2026/05/12/foxconn-confirms-cyberattack-after-nitrogen-claims-apple-nvidia-data-theft/5239144))
- 공개 샘플을 본 연구자들은 일부 파일에 하드웨어 회로도·부품 정보가 있는 것으로 봤습니다. [보도] ([Industrial Cyber, Ransomware attacks on West Pharmaceutical and Foxconn (2026.05.14)](https://industrialcyber.co/manufacturing/ransomware-attacks-on-west-pharmaceutical-and-foxconn-highlight-growing-cyber-risks-to-manufacturing-sector/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: The Register, Industrial Cyber.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 해외 공장의 외부 접속 장비와 본사-공장 간 계정 신뢰 관계부터 점검합니다.
- **고객사 설계 자료:** 고객사 도면·사양 문서는 별도 저장소에 두고 반출을 감시합니다.

## 참고 자료

- The Register, Foxconn confirms cyberattack after Nitrogen claims Apple, Nvidia data theft (2026.05.12): https://www.theregister.com/cyber-crime/2026/05/12/foxconn-confirms-cyberattack-after-nitrogen-claims-apple-nvidia-data-theft/5239144
- Industrial Cyber, Ransomware attacks on West Pharmaceutical and Foxconn (2026.05.14): https://industrialcyber.co/manufacturing/ransomware-attacks-on-west-pharmaceutical-and-foxconn-highlight-growing-cyber-risks-to-manufacturing-sector/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
