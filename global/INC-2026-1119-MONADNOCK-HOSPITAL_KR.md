# [사고 기록] Monadnock Community Hospital (미국)

> 한 줄 요약: 네트워크·전화 장애, 영상의학·검사 서비스 중단. 사이버 보안 사고, 원인 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1119-MONADNOCK-HOSPITAL |
| 대상 | Monadnock Community Hospital (미국) |
| 구분 | 해외 |
| 발생일 | 11.9 |
| 공개일 | 11.19 |
| 유형 | 서비스 중단 |
| 피해 | 네트워크·전화 장애, 영상의학·검사 서비스 중단 |
| 원인 | 사이버 보안 사고, 원인 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 가용성 (추정) |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 뉴햄프셔주 필수의료 병원 Monadnock Community Hospital이 11월 9일부터 사이버 보안 관련 네트워크·전화 장애를 겪었습니다 [공식].
- 11월 19일 공지에서도 장애가 이어졌고, 영상의학·검사·팩스는 11월 23일까지 못 쓸 것으로 봤습니다 [공식].

## 2. 공격 기법

- 환자 정보 탈취 여부와 원인은 아직 밝혀지지 않았습니다. [보도] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: HIPAA Journal.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 원격 접속 장비와 관리자 계정부터 점검합니다.
- **진료 연속성:** 영상·검사 결과를 네트워크 없이 넘길 수 있는 수기 절차를 미리 둡니다.

## 참고 자료

- HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11.20): https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
