# [사고 기록] 창이공항 그룹 (Changi Airport Group, 싱가포르)

> 한 줄 요약: 승객 약 170만 명 예약·여권 정보. 운영 지원 클라우드 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1210-CHANGI-AIRPORT |
| 대상 | 창이공항 그룹 (Changi Airport Group, 싱가포르) |
| 구분 | 해외 |
| 발생일 | 12.6 탐지 |
| 공개일 | 12.10 |
| 유형 | 정보 유출 |
| 피해 | 승객 약 170만 명 예약·여권 정보 |
| 원인 | 운영 지원 클라우드 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 싱가포르 창이공항 그룹이 12월 10일 승객 약 170만 명의 예약·여권 정보가 탈취됐다고 밝혔습니다 [공식].
- 운항은 정상이었고, 개인정보보호위원회(PDPC)가 조사에 들어갔습니다 [보도].

## 2. 공격 기법

- 12월 6일 공항 운영을 지원하는 클라우드 기반 시스템에서 무단 접근을 탐지했고 나흘 뒤 공개했습니다. [보도] ([Nation Thailand, Changi hack detected on Dec 6 exposed 1.7m passengers' data (2026.12)](https://www.nationthailand.com/news/world/40074508))
- 항공편 예약 관련 개인정보와 여권 정보가 나갔고 카드·계좌 정보는 없었습니다. [공식] ([SecurityWeek, In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban (2026.12)](https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/))
- 영향 시스템을 격리하고 외부 전문가를 불렀습니다. 민간항공청(CAAS)은 항공 업계에 시스템 모니터링 강화를 지시했습니다. [보도] ([Nation Thailand, Changi hack detected on Dec 6 exposed 1.7m passengers' data (2026.12)](https://www.nationthailand.com/news/world/40074508))
- 침투 방법·취약점 종류는 미공개이고, 같은 시기 일본의 Amadeus 장애와는 무관하다고 했습니다. 찾아본 곳: 창이공항 공지 페이지(본문 미표시), Nation Thailand, SecurityWeek. [보도] ([Nation Thailand, Changi hack detected on Dec 6 exposed 1.7m passengers' data (2026.12)](https://www.nationthailand.com/news/world/40074508))

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 여권 정보가 든 클라우드 시스템의 접근 계정·API 키·외부 노출 설정부터 점검합니다.
- **여권 정보:** 예약 연계 시스템의 여권 정보는 보존 기한을 짧게 두고 대량 조회를 탐지합니다.

## 참고 자료

- SecurityWeek, In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban (2026.12.11): https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/
- Nation Thailand, Changi hack detected on Dec 6 exposed 1.7m passengers' data (2026.12.11): https://www.nationthailand.com/news/world/40074508

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
