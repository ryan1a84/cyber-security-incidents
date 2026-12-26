# [사고 기록] Kelag (전력, 오스트리아)

> 한 줄 요약: 고객 최대 24만 명 정보, 121명은 계좌 정보 유출. 홈페이지 사이버 공격, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1223-KELAG |
| 대상 | Kelag (전력, 오스트리아) |
| 구분 | 해외 |
| 발생일 | 12.20 |
| 공개일 | 12.23 |
| 유형 | 정보 유출 |
| 피해 | 고객 최대 24만 명 정보, 121명은 계좌 정보 유출 |
| 원인 | 홈페이지 사이버 공격, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- 오스트리아 케른텐주 전력사 Kelag가 12.23 사이버 공격으로 고객 최대 24만 명의 정보가 유출됐을 수 있다고 공개했습니다. [보도]
- 계좌 정보가 유출된 121명에게는 개별 연락했습니다. 고객 포털은 잠시 멈췄다가 복구했고 에너지 공급에는 영향이 없습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Anadolu, Cyberattack on Austrian energy firm Kelag may affect 240,000 customer records (2026.12)](https://aa.com.tr/en/asia-pacific/cyberattack-on-austrian-energy-firm-kelag-may-affect-240-000-customer-records/4169131))
- 찾아본 곳: Anadolu, BornCity.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 경로가 나오기 전까지 고객 DB 대량 조회·내려받기 임계치 경보와 외부 접속 계정·세션 재발급을 먼저 적용합니다.
- **대량 조회 차단:** 조회 화면·API에 계정별 호출 한도와 순차 조회 탐지를 걸어 자동 수집을 막습니다.
- **사칭 피싱 안내:** 이름·연락처가 나간 고객에게 어떤 항목이 유출됐는지와 의심 연락 신고 창구를 함께 알립니다.

## 참고 자료

- Anadolu, Cyberattack on Austrian energy firm Kelag may affect 240,000 customer records (2026.12.23): https://aa.com.tr/en/asia-pacific/cyberattack-on-austrian-energy-firm-kelag-may-affect-240-000-customer-records/4169131
- BornCity, Sicherheits-News Sammelbeitrag (2026.12.24): https://borncity.com/blog/2026/12/24/sicherheits-news-sammelbeitrag-zum-24-12-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
