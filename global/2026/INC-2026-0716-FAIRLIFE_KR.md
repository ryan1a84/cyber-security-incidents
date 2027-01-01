# [사고 기록] 페어라이프 (코카콜라 자회사, 미국)

> 한 줄 요약: 코카콜라 자회사 페어라이프 미국 생산 중단. 랜섬웨어, 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0716-FAIRLIFE |
| 대상 | 페어라이프 (코카콜라 자회사, 미국) |
| 구분 | 해외 |
| 발생일 | - |
| 공개일 | 7.16 |
| 유형 | 랜섬웨어 |
| 피해 | 미국 공장 유제품 생산 일시 중단 |
| 원인 | 랜섬웨어 침입, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 코카콜라가 SEC 8-K로 자회사 페어라이프의 랜섬웨어 피해를 신고했습니다 [공식]. 생산 관련 시스템까지 접근당해 미국 공장 생산을 멈췄습니다.
- 캐나다 생산은 영향이 없었고, 제품 품질·안전에는 문제가 없다고 밝혔습니다.
- Comparitech는 약 10일 뒤 대부분 생산이 재개됐고 Anubis 조직이 약 1TB 탈취를 주장했다고 정리했습니다 [보도].

## 2. 공격 기법

- 무단 접근을 탐지한 뒤 사고 대응·업무 연속성 절차를 가동했다고 밝혔습니다. [공식] ([BleepingComputer, Coca-Cola says Fairlife ransomware attack halts US dairy production (2026.07)](https://bleepingcomputer.com/news/security/coca-cola-says-fairlife-ransomware-attack-halts-us-dairy-production))
- 생산 관련 시스템이 접근당해 미국 공장 생산을 일시 중단했습니다. [공식] ([BleepingComputer, Coca-Cola says Fairlife ransomware attack halts US dairy production (2026.07)](https://bleepingcomputer.com/news/security/coca-cola-says-fairlife-ransomware-attack-halts-us-dairy-production))
- Anubis 조직이 범행과 약 1TB 데이터 탈취를 주장했습니다. [주장] ([Comparitech, Ransomware roundup: July 2026 (2026.08)](https://www.comparitech.com/news/ransomware-roundup-july-2026/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: BleepingComputer(8-K 인용), Comparitech, WiseGuru 주간 정리. [보도] ([WiseGuru, Weekly Review 2026-07-20 (2026.07)](https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 외부 노출 장비(VPN·Citrix 등) 패치 상태와 원격 접속 계정 MFA부터 점검합니다.
- **IT·OT 분리:** 업무망이 뚫려도 생산 설비 제어망까지 번지지 않도록 망을 나누고 경계를 감시합니다.

## 참고 자료

- BleepingComputer, 코카콜라 페어라이프 랜섬웨어로 미국 생산 중단 (2026.7.16): https://bleepingcomputer.com/news/security/coca-cola-says-fairlife-ransomware-attack-halts-us-dairy-production
- Comparitech, Ransomware roundup: July 2026 (2026.8.5): https://www.comparitech.com/news/ransomware-roundup-july-2026/
- WiseGuru, Weekly Review 2026-07-20 (2026.7.20): https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
