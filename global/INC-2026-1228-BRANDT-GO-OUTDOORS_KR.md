# [사고 기록] Brandt (주 정부 수렵·낚시 면허 플랫폼 Go Outdoors, 미국)

> 한 줄 요약: 플로리다·조지아 등 8개 주 면허 이용자 정보 일부 유출, 인원·항목 조사 중. 면허 플랫폼 업체 시스템 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1228-BRANDT-GO-OUTDOORS |
| 대상 | Brandt (주 정부 수렵·낚시 면허 플랫폼 Go Outdoors, 미국) |
| 구분 | 해외 |
| 발생일 | 12.24 |
| 공개일 | 12.28 |
| 유형 | 정보 유출 |
| 피해 | 플로리다·조지아 등 8개 주 면허 이용자 정보 일부 유출, 인원·항목 조사 중 |
| 원인 | 면허 플랫폼 업체 시스템 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-01 |

## 1. 사건 개요

- 12.24~12.25: 업체가 침입을 발견했습니다. 12.26까지 침입 지점을 막았습니다. [보도]
- 12.28: 플로리다주 야생동물위원회가 고객 정보 일부 유출을 공지했습니다. [보도]
- 조지아·아이다호·노스캐롤라이나·오클라호마·사우스캐롤라이나·테네시·버지니아도 영향을 알렸습니다. [보도]
- 사회보장번호가 포함됐는지는 확인되지 않았습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([DysruptionHub, Cyber intrusion at Brandt (2026.12.30)](https://dysruptionhub.com/brandt-go-outdoors-harvest-reporting/))
- 찾아본 곳: DysruptionHub, All About Cookies, East Idaho News, CBS19, WFLX.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 여러 기관이 함께 쓰는 면허 시스템은 기관별로 데이터와 키를 나눕니다.
- **수집 항목:** 면허 발급 뒤 사회보장번호 원문은 지우거나 토큰으로 바꿉니다.

## 참고 자료

- DysruptionHub, Cyber intrusion at Brandt (2026.12.30): https://dysruptionhub.com/brandt-go-outdoors-harvest-reporting/
- WFLX, FWC reports security breach (2026.12.29): https://www.wflx.com/2026/12/29/fwc-reports-security-breach-involving-florida-fishing-hunting-license-platform/
- All About Cookies, Go Outdoors license data breach (2026.12.31): https://allaboutcookies.org/go-outdoors-hunting-fishing-license-data-breach
- CBS19, Multiple Virginia departments hit (2026.12.31): https://www.cbs19news.com/news/multiple-virginia-departments-hit-by-cyberattacks/article_b08dbec8-ce1d-49f8-a457-a2da6c376498.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
