# [사고 기록] PointClickCare (요양시설 전자의무기록, 캐나다)

> 한 줄 요약: 미국·캐나다 요양시설 입소자 기록·투약 관리 중단. 의심 활동 탐지 뒤 플랫폼 차단, 원인 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1225-POINTCLICKCARE |
| 대상 | PointClickCare (요양시설 전자의무기록, 캐나다) |
| 구분 | 해외 |
| 발생일 | 12.25 |
| 공개일 | 12.25 |
| 유형 | 서비스 중단 |
| 피해 | 미국·캐나다 요양시설 입소자 기록·투약 관리 중단 |
| 원인 | 의심 활동 탐지 뒤 플랫폼 차단, 원인 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- PointClickCare는 12월 25일 의심 활동을 탐지해 요양시설용 전자의무기록 플랫폼을 예방 차원에서 내렸습니다. 중단은 미국 동부시간 오전 5시부터 시작됐습니다. [보도]
- 미국과 캐나다에서 투약 기록, 약국 연결, 로그인이 멈췄고 예비 투약 기록 서비스도 쓸 수 없었습니다. 회사는 요양시설 2만 7천 곳이 자사 네트워크를 쓴다고 소개합니다. [보도]
- 무단 접근과 환자 정보 유출은 확인되지 않았습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([DysruptionHub, PointClickCare takes senior care platform offline over cyber concerns (2026.12)](https://dysruptionhub.com/pointclickcare-senior-care-records-outage/))
- 찾아본 곳: DysruptionHub.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 투약 기록은 공급사의 예비 서비스가 함께 멈출 수 있으므로 시설 안에 별도 사본을 둡니다.
- **예비 서비스 분리:** 공급사는 예비 투약 기록 서비스를 본 플랫폼과 다른 인증·인프라에 둡니다.

## 참고 자료

- DysruptionHub, PointClickCare takes senior care platform offline over cyber concerns (2026.12.25): https://dysruptionhub.com/pointclickcare-senior-care-records-outage/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
