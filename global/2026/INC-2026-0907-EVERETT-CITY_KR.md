# [사고 기록] 에버렛시청 (매사추세츠, 미국)

> 한 줄 요약: 매사추세츠주 에버렛시 내부망에 사이버 사고가 나 시청이 하루 이상 문을 닫음. 경찰·소방은 정상, 원인 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0907-EVERETT-CITY |
| 대상 | 에버렛시청 (매사추세츠, 미국) |
| 구분 | 해외 |
| 발생일 | 9.6 |
| 공개일 | 9.7 |
| 유형 | 서비스 중단 |
| 피해 | 시청 내부망 장애, 시청 대민 업무 중단 |
| 원인 | 내부망 사이버 사고, 원인 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 에버렛시는 9월 6일(일) 저녁 내부 네트워크와 시스템에 영향을 준 사이버 사고를 발견했습니다. 9월 8일 시청을 닫고 필수 인력만 출근시켰습니다 [보도].
- 경찰·소방·공공사업·공립학교는 정상 운영됐고, 시장은 IT 부서와 경찰이 복구와 조사 중이라고 했습니다 [보도].

## 2. 공격 기법

- 사고는 일요일 저녁 발견됐고 시 내부망과 시스템에 영향을 줬습니다. [보도] ([The Record, Springfield schools, Everett City Hall in Massachusetts hit by cyber incidents (2026.9)](https://therecord.media/springfield-schools-everett-city-hall-massachusetts-cyber-incidents))
- 시청 재개 시점은 당시 정해지지 않았습니다. [보도] ([The Record, Springfield schools, Everett City Hall in Massachusetts hit by cyber incidents (2026.9)](https://therecord.media/springfield-schools-everett-city-hall-massachusetts-cyber-incidents))
- GRC Solutions는 원인 미상, 데이터 탈취 정황 없음으로 정리했습니다. [보도] ([GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10)](https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/))
- 침투 방법·취약점 종류는 미공개. 찾아본 곳: The Record, GRC Solutions 9월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 주말에 생긴 관리자 계정 로그인·대량 파일 변경을 휴일에도 받아 볼 수 있게 알림 체계를 둡니다.
- **피해 줄이기:** 대민 업무 시스템과 행정 내부망을 나눠, 한쪽이 멈춰도 민원 창구는 수기로 돌릴 절차를 마련합니다.

## 참고 자료

- The Record, Springfield schools, Everett City Hall in Massachusetts hit by cyber incidents (2026.9.8): https://therecord.media/springfield-schools-everett-city-hall-massachusetts-cyber-incidents
- GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
