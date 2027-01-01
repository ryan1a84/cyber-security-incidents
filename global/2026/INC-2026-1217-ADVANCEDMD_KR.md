# [사고 기록] AdvancedMD (진료소용 의료 소프트웨어, 미국)

> 한 줄 요약: 전자의무기록·처방·청구 중단, 의료진 6만 5천 명 이용. 시스템 비인가 활동 탐지 뒤 전체 차단, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1217-ADVANCEDMD |
| 대상 | AdvancedMD (진료소용 의료 소프트웨어, 미국) |
| 구분 | 해외 |
| 발생일 | 12.17 탐지 |
| 공개일 | 12.17 |
| 유형 | 서비스 중단 |
| 피해 | 전자의무기록·처방·청구 중단, 의료진 6만 5천 명 이용 |
| 원인 | 시스템 비인가 활동 탐지 뒤 전체 차단, 경로 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- AdvancedMD는 12월 17일 시스템에서 비인가 활동을 발견해 클라우드 플랫폼 전체를 내렸습니다. 전자의무기록, 예약, 전자처방, 원격진료, 보험 청구가 멈췄습니다. [보도]
- 의료진 6만 5천여 명, 진료소 1만 4천 곳, 청구 대행사 900곳이 쓰는 서비스입니다. 12월 22일에도 복구 중이었고 전자처방과 외부 연동은 뒤 순서로 미뤘습니다. [보도]
- 회사는 현재로서는 환자 정보가 관련됐다고 보지 않는다고 했으나 조사는 끝나지 않았습니다. [보도]

## 2. 공격 기법

- 회사는 모든 이용자에게 비밀번호를 바꾼 뒤 다시 접속하도록 요구했습니다. [보도] ([SecurityWeek, Cyberattack Disrupts Healthcare Platform Used by 65,000 US Practitioners (2026.12)](https://www.securityweek.com/cyberattack-disrupts-healthcare-platform-used-by-65000-us-practitioners/))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([SecurityWeek, Cyberattack Disrupts Healthcare Platform Used by 65,000 US Practitioners (2026.12)](https://www.securityweek.com/cyberattack-disrupts-healthcare-platform-used-by-65000-us-practitioners/))
- 찾아본 곳: SecurityWeek, DysruptionHub.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 의료 SaaS가 멈출 때 쓸 예약표와 투약 목록의 오프라인 사본을 매일 받아 둡니다.
- **협력사 연결 차단 절차:** 연동사 Redox처럼 사고가 난 업체와의 연결을 즉시 끊고 다시 여는 기준을 미리 정합니다.

## 참고 자료

- SecurityWeek, Cyberattack Disrupts Healthcare Platform Used by 65,000 US Practitioners (2026.12.22): https://www.securityweek.com/cyberattack-disrupts-healthcare-platform-used-by-65000-us-practitioners/
- DysruptionHub, AdvancedMD takes health care software offline over cybersecurity concern (2026.12.18): https://dysruptionhub.com/advancedmd-health-care-software-outage/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
