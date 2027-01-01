# [사고 기록] 콜로라도주 myColorado 앱 (미국)

> 한 줄 요약: 약 10만 명 신분증·차량등록·보험카드 업로드 문서. AWS 환경 무단 접근, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1118-MYCOLORADO-APP |
| 대상 | 콜로라도주 myColorado 앱 (미국) |
| 구분 | 해외 |
| 발생일 | 미공개 |
| 공개일 | 11.18 |
| 유형 | 정보 유출 |
| 피해 | 약 10만 명 신분증·차량등록·보험카드 업로드 문서 |
| 원인 | AWS 환경 무단 접근, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 콜로라도주 정보기술청(OIT)이 주 디지털 ID 앱 myColorado의 무단 접근을 확인하고 앱을 내렸습니다 [공식].
- 사용자 약 210만 명 중 약 10만 명이 올린 신분증·차량등록증·보험카드 사진과 PDF가 영향권이고, 결제 정보는 무관합니다 [공식].

## 2. 공격 기법

- 공격자가 AWS 환경의 자동 위협 탐지에 걸리면서 침해가 드러났습니다. [보도] ([SecurityWeek, 100,000 Potentially Impacted by Colorado Data Breach (2026.11)](https://www.securityweek.com/100000-potentially-impacted-by-colorado-data-breach/))
- 앱은 11월 18일 중단됐고 11월 30일부터 개별 통지가 시작됐습니다. [보도] ([Strobes, November 2026 Data Breaches and What Was Exposed (2026.12)](https://strobes.co/blog/top-data-breaches-november-2026/))
- 침투 방법·취약점 종류는 미공개.
- 찾아본 곳: SecurityWeek, Strobes 11월 정리.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 문서 저장 버킷에 닿는 앱 백엔드 권한과 AWS 접근 키부터 점검합니다.
- **문서 보관:** 신분증 사본은 별도 키로 암호화하고 앱 표시용 권한과 나눕니다.

## 참고 자료

- SecurityWeek, 100,000 Potentially Impacted by Colorado Data Breach (2026.11.27): https://www.securityweek.com/100000-potentially-impacted-by-colorado-data-breach/
- Strobes, November 2026 Data Breaches and What Was Exposed (2026.12): https://strobes.co/blog/top-data-breaches-november-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
