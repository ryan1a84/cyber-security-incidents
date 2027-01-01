# [사고 기록] ConnectWise ScreenConnect 경유 MSP (여러 나라)

> 한 줄 요약: MSP 6곳 경유 47개 조직, 단말 286대 이상. MSP 원격관리 도구로 악성 클라이언트 배포, 최초 경로 미확정.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1111-SCREENCONNECT-MSP |
| 대상 | ConnectWise ScreenConnect 경유 MSP (여러 나라) |
| 구분 | 해외 |
| 발생일 | 11.11 |
| 공개일 | 11.11 |
| 유형 | 공급망 |
| 피해 | MSP 6곳 경유 47개 조직, 단말 286대 이상 |
| 원인 | MSP 원격관리 도구로 악성 클라이언트 배포, 최초 경로 미확정 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 (추정) |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 11월 11일 Huntress가 공격을 찾았고 ConnectWise가 그날 밤 보안 공지를 냈습니다 [공식].
- MSP 6곳을 거쳐 47개 조직의 단말 286대 이상이 피해를 봤고 숫자는 늘고 있었습니다 [보도].
- ConnectWise는 예방 조치로 약 400개 파트너 환경에서 서드파티 확장 5종을 껐습니다 [공식].

## 2. 공격 기법

- ScreenConnect의 Run Command 기능으로 MSP 관리 대상 단말에 공격자용 ScreenConnect 클라이언트를 설치했습니다. [보도] ([BleepingComputer, Active ScreenConnect attacks breach MSPs, impact dozens of organizations (2026.11.11)](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations))
- ConnectWise는 파트너 계정 무단 접근을 확인했고 서드파티 확장(Labtech Plus·RMM Plus 등) 악용을 의심했습니다. [공식] ([BleepingComputer, Active ScreenConnect attacks breach MSPs, impact dozens of organizations (2026.11.11)](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations))
- Huntress는 탈취 자격증명이나 운영자 세션 탈취 쪽을 가리켰습니다. 최초 경로는 확정되지 않았습니다. [보도] ([BleepingComputer, Active ScreenConnect attacks breach MSPs, impact dozens of organizations (2026.11.11)](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations))

## 3. 재발 방지 점검 포인트

- **MSP 원격관리:** MSP 원격관리 계정에 MFA를 걸고 승인된 확장만 쓰게 합니다. (추정 경로 기준)
- **명령 실행 감시:** Run Command 이력을 보고 새 원격 클라이언트 설치를 탐지합니다.
- **고객사:** MSP 도구로 들어오는 원격 접속 범위를 계약에 맞춰 제한합니다.

## 참고 자료

- BleepingComputer, Active ScreenConnect attacks breach MSPs, impact dozens of organizations (2026.11.11): https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
