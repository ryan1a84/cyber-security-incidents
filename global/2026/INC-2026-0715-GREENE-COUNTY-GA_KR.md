# [사고 기록] 그린 카운티 (조지아주, 미국)

> 한 줄 요약: 조지아주 카운티 전산 공격으로 서버 전체 오프라인. 데이터 탈취 증거는 없음, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0715-GREENE-COUNTY-GA |
| 대상 | 그린 카운티 (조지아주, 미국) |
| 구분 | 해외 |
| 발생일 | 7.9 |
| 공개일 | 7.15 |
| 유형 | 서비스 중단 |
| 피해 | 카운티 서버 전체 오프라인, 유출 증거 없음 |
| 원인 | 카운티 네트워크 공격, 경로 미공개 |
| 피해 규모 | 작음 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 조지아주 그린 카운티가 7월 9일(목) 전산 공격을 탐지하고, 위탁 IT 업체가 카운티 서버를 모두 내렸다고 밝혔습니다 [공식].
- 보안관실과 911 신고 시스템은 영향이 없었습니다. 공개일은 열어 본 보도일(7.15) 기준입니다.

## 2. 공격 기법

- 공격을 탐지한 뒤 위탁 IT 업체가 문제를 격리하려고 모든 서버를 오프라인으로 돌렸습니다. [공식] ([FOX 5 Atlanta, Why Greene County took its entire computer network offline (2026.07)](https://www.fox5atlanta.com/news/why-greene-county-took-its-entire-computer-network-offline))
- 개인정보나 카운티 정보가 접근·탈취된 증거는 없다고 밝혔습니다. [공식] ([FOX 5 Atlanta, Why Greene County took its entire computer network offline (2026.07)](https://www.fox5atlanta.com/news/why-greene-county-took-its-entire-computer-network-offline))
- 어떻게 침입했는지, 어떤 악성코드였는지는 아직 확인되지 않았습니다. INC가 범행을 주장했다는 정리가 있습니다. [보도] ([BlackFog, The State of Ransomware July 2026 (2026.08)](https://www.blackfog.com/the-state-of-ransomware-july-2026/))
- 찾아본 곳: FOX 5 Atlanta, BlackFog 7월 정리. 침투 방법·취약점 종류는 미공개.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 위탁 IT 업체의 원격 관리 도구와 계정이 카운티 망에 어떻게 닿는지 점검합니다.
- **복구:** 서버를 통째로 내렸을 때 민원 업무를 살릴 복구 순서와 오프라인 백업을 정해 둡니다.

## 참고 자료

- FOX 5 Atlanta, Why Greene County took its entire computer network offline (2026.7.15): https://www.fox5atlanta.com/news/why-greene-county-took-its-entire-computer-network-offline
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
