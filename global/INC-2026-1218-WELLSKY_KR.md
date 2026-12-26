# [사고 기록] WellSky (방문간호·호스피스 소프트웨어, 미국)

> 한 줄 요약: 방문간호·호스피스 기록·일정·급여 확인 중단. 의심 활동 탐지 뒤 플랫폼 차단, 원인 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1218-WELLSKY |
| 대상 | WellSky (방문간호·호스피스 소프트웨어, 미국) |
| 구분 | 해외 |
| 발생일 | 12.17 |
| 공개일 | 12.18 |
| 유형 | 서비스 중단 |
| 피해 | 방문간호·호스피스 기록·일정·급여 확인 중단 |
| 원인 | 의심 활동 탐지 뒤 플랫폼 차단, 원인 미공개 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-27 |

## 1. 사건 개요

- WellSky는 12월 17일 저녁 방문간호·호스피스·개인 돌봄 소프트웨어를 긴급 점검으로 내렸고, 다음 날 의심 활동을 탐지했다고 밝혔습니다. [보도]
- 이 회사 소프트웨어는 2만여 곳에서 쓰입니다. 일정, 방문 기록, 급여 확인이 막혔고 12월 20일 오전까지 복구되지 않았습니다. 환자 정보 영향은 공개되지 않았습니다. [보도]

## 2. 공격 기법

- 재접속 조건으로 비밀번호 재설정과 다중 인증 등록을 요구했습니다. 계정 악용이 원인인지는 밝히지 않았습니다. [보도] ([DysruptionHub, WellSky takes home care platforms offline over cybersecurity concern (2026.12)](https://dysruptionhub.com/wellsky-home-care-cybersecurity-outage/))
- 침투 방법·취약점 종류는 미공개입니다. [보도] ([DysruptionHub, WellSky takes home care platforms offline over cybersecurity concern (2026.12)](https://dysruptionhub.com/wellsky-home-care-cybersecurity-outage/))
- 찾아본 곳: DysruptionHub.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 돌봄 기관은 방문 일정과 투약 목록을 오프라인으로 뽑아 두고 전화 연락망을 유지합니다.
- **다중 인증 기본 적용:** 의료 SaaS는 사고 뒤가 아니라 평소에 모든 계정에 다중 인증을 켭니다.

## 참고 자료

- DysruptionHub, WellSky takes home care platforms offline over cybersecurity concern (2026.12.20): https://dysruptionhub.com/wellsky-home-care-cybersecurity-outage/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
