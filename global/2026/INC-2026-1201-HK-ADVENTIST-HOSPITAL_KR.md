# [사고 기록] 홍콩 어드벤티스트 병원 (스텁스로드·췬완 두 곳, 홍콩)

> 한 줄 요약: 약 161만 명 이름·신분증번호·진료기록·영상 판독서 접근. 환자 포털 이상 활동 뒤 환자 기록 시스템 무단 접근.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1201-HK-ADVENTIST-HOSPITAL |
| 대상 | 홍콩 어드벤티스트 병원 (스텁스로드·췬완 두 곳, 홍콩) |
| 구분 | 해외 |
| 발생일 | 11.18 탐지 |
| 공개일 | 12.1 |
| 유형 | 정보 유출 |
| 피해 | 약 161만 명 이름·신분증번호·진료기록·영상 판독서 접근 |
| 원인 | 환자 포털 이상 활동 뒤 환자 기록 시스템 무단 접근 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 (추정) |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 11.18께: 스텁스로드 병원 웹 포털에서 이상 활동을 발견했습니다. [보도]
- 12.1: 1,244명이 대상이고 진료기록은 빠졌다고 공지했습니다. [보도]
- 12.31: 161만 명으로 늘렸습니다. 스텁스로드 약 64만 6천 명, 췬완 약 96만 5천 명입니다. 두 곳의 중복 여부는 밝히지 않았습니다. [보도]
- 정부 전자건강기록 연결이 끊겼습니다. [보도]

## 2. 공격 기법

- 웹 포털에서 환자 기록 시스템으로 어떻게 옮겨 갔는지는 미공개입니다. [보도] ([HOL, Hong Kong Adventist Hospital breach expansion (2026.12.31)](https://hol.org/blog/hong-kong-adventist-hospital-breach-expansion))
- 찾아본 곳: The Standard, HOL.

## 3. 재발 방지 점검 포인트

- **환자 포털:** 포털 서버에서 진료기록 시스템으로 바로 가는 길을 끊고 필요한 조회만 중계합니다. (추정 경로 기준)
- **1차 조사:** 첫 발표 전에 연결된 병원과 부서까지 로그를 확인합니다.

## 참고 자료

- The Standard, HK Adventist Hospital data breach expands to 1.61m (2026.12.31): https://www.thestandard.com.hk/news/article/352816/HK-Adventist-Hospital-data-breach-expands-to-161m-across-two-branches
- HOL, Hong Kong Adventist Hospital breach expansion (2026.12.31): https://hol.org/blog/hong-kong-adventist-hospital-breach-expansion

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
