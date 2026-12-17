# [사고 기록] 'City-Forum' Salesforce·ServiceNow 게스트 포털 데이터 탈취 캠페인 (여러 나라)

> 한 줄 요약: 통신·금융·SW·공공 포털 데이터 무인증 수집. 게스트(무인증) 사용자 권한 과다 설정 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0812-CITY-FORUM |
| 대상 | 'City-Forum' Salesforce·ServiceNow 게스트 포털 데이터 탈취 캠페인 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 2025.3~ |
| 공개일 | 8.12 |
| 유형 | 정보 유출 |
| 피해 | 통신·금융·SW·공공 포털 데이터 무인증 수집 |
| 원인 | 게스트(무인증) 사용자 권한 과다 설정 악용 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 보안업체 Reco가 Salesforce Experience Cloud·ServiceNow 포털의 게스트(무인증) 접근을 악용해 데이터를 긁어 가는 'City-Forum' 캠페인을 공개했습니다 [보도]. 플랫폼 자체 침해가 아니라 고객사가 익명 사용자에게 열어 둔 데이터를 가져간 것입니다. 피해 기관 수는 공개되지 않았습니다.

## 2. 공격 기법

- Salesforce Aura·LWR 사이트의 무인증 게스트 접근을 악용했고, LWR의 UI-API 게스트 경로가 실제 공격에 쓰인 첫 사례라고 했습니다. [보도] ([SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08)](https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/))
- 공격자는 Go로 만든 단일 자체 도구로 ServiceNow 서비스 포털 검색 엔드포인트와 LWR GraphQL을 훑어 데이터를 뽑았습니다. [보도] ([SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08)](https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/))
- 한 IP에서 2025년 3월부터 바꾸지 않고 스캔했으며, 가장 많이 당한 대상에선 이벤트 56만 건이 넘게 기록됐습니다. [보도] ([SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08)](https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/))
- 표적은 통신·금융·SW 업체·공공 포털로 추정되며, 자가 가입이 켜진 곳은 인증 사용자로 바꿀 수도 있다고 했습니다. [보도] ([SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08)](https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/))

## 3. 재발 방지 점검 포인트

- **게스트 권한:** Experience Cloud·ServiceNow 포털의 게스트 사용자 객체·필드 권한과 검색 노출을 전수 점검해 닫습니다.
- **탐지:** 게스트 세션의 대량 Aura·GraphQL·검색 API 호출을 IP 단위로 경보합니다.
- **자가 가입:** 쓰지 않는 포털 자가 가입을 끕니다.

## 참고 자료

- SecurityWeek, Stealthy 'City-Forum' Attacks Target Salesforce and ServiceNow With Custom Toolset (2026.08.12): https://www.securityweek.com/stealthy-city-forum-attacks-target-salesforce-and-servicenow-with-custom-toolset/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
