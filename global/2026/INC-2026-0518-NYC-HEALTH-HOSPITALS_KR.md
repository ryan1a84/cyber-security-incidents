# [사고 기록] NYC 헬스+호스피털스 (뉴욕시 공공병원, 미국)

> 한 줄 요약: 180만 명 이상 의료·주민번호급 ID·지문 유출. 협력사 침해 경유.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0518-NYC-HEALTH-HOSPITALS |
| 대상 | NYC 헬스+호스피털스 (뉴욕시 공공병원, 미국) |
| 구분 | 해외 |
| 발생일 | 2025.11~2.2 (2.2 탐지) |
| 공개일 | 5.18 |
| 유형 | 정보 유출 |
| 피해 | 180만 명 이상 의료·신분증·지문 정보 |
| 원인 | 외부 협력사 침해 경유 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 뉴욕시 공공의료기관 NYC 헬스+호스피털스가 최소 180만 명 정보 유출을 미국 보건복지부(HHS)에 신고했고, 5월 18일 보도로 알려졌습니다 [보도]. 이름을 밝히지 않은 외부 협력사 침해가 원인이라고 했습니다 [공식].

## 2. 공격 기법

- 2월 2일 공격을 탐지했고, 공격자는 2025년 11월부터 2026년 2월까지 접근해 파일을 복사했습니다. [공식] ([TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18)](https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/))
- 침해는 이름을 밝히지 않은 외부 협력사를 거쳐 일어났습니다. [공식] ([TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18)](https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/))
- 유출 항목은 보험·진단·처방·검사·영상, 청구 정보, 사회보장번호·여권·운전면허, 지문·손바닥 정보, 정밀 위치 정보입니다. [공식] ([TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18)](https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/))
- 왜 생체 정보를 보관했는지는 설명하지 않았습니다. [보도] ([TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18)](https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/))

## 3. 재발 방지 점검 포인트

- **협력사 접속:** 병원 시스템에 닿는 협력사 계정은 기간·범위를 정해 주고 접속 기록을 병원이 직접 봅니다.
- **장기 잠복 탐지:** 협력사 계정의 대량 파일 복사를 3개월 넘게 놓치지 않도록 반출량 기준 경보를 둡니다.
- **생체 정보:** 바꿀 수 없는 지문·손바닥 정보는 원본 보관을 피하고 필요한 곳에만 둡니다.

## 참고 자료

- TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18): https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/
- Privacy Guides, Data Breach Roundup (May 15 - 21, 2026) (2026.05.22): https://www.privacyguides.org/news/2026/05/22/data-breach-roundup-may-15-21-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
