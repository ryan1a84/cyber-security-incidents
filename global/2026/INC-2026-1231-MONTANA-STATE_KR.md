# [사고 기록] 몬태나주 정부 (주 전산·법원 전자소송, 미국)

> 한 줄 요약: 직원 로그인 장애, 법원 전자소송 약 하루 중단, 유출 여부 미공개. 주 전산 보안 사고, 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1231-MONTANA-STATE |
| 대상 | 몬태나주 정부 (주 전산·법원 전자소송, 미국) |
| 구분 | 해외 |
| 발생일 | 12.30 |
| 공개일 | 12.31 |
| 유형 | 서비스 중단 |
| 피해 | 직원 로그인 장애, 법원 전자소송 약 하루 중단, 유출 여부 미공개 |
| 원인 | 주 전산 보안 사고, 경로 미공개 |
| 피해 규모 | 중간 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 미공개 |
| 무너진 통제 (실무 관점) | 미공개 |
| ATT&CK 초기 침투 | 미상 (경로 미공개) |
| 근거 | [보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 12.30: 주 전산에 보안 사고가 나 직원들이 로그인하지 못했습니다. [보도]
- 12.31: 행정부가 사고를 인정하고 전 직원 비밀번호를 바꾸게 했습니다. 시스템은 복구됐습니다. [보도]
- 사이버 공격인지, 개인정보에 접근했는지는 밝히지 않았습니다. [보도]

## 2. 공격 기법

- 침투 방법·취약점 종류는 미공개입니다. [보도] ([Montana Free Press, State government servers victim of security incident (2026.12.31)](https://montanafreepress.org/2026/12/31/montana-it-security-incident/))
- 찾아본 곳: Montana Free Press, Daily Montanan, DysruptionHub.

## 3. 재발 방지 점검 포인트

- **원인 미공개:** 전 직원 비밀번호를 바꿀 때 세션과 토큰도 함께 끊습니다.
- **법원 기한:** 전자소송이 멈출 때 서류 기한을 자동으로 늘리는 규칙을 둡니다.

## 참고 자료

- Montana Free Press, State government servers victim of security incident (2026.12.31): https://montanafreepress.org/2026/12/31/montana-it-security-incident/
- Daily Montanan, State suffers cybersecurity incident (2026.12.31): https://dailymontanan.com/2026/12/31/state-suffers-cybersecurity-incident/
- DysruptionHub, State of Montana (2026.12.31): https://dysruptionhub.com/incidents/profiles/state-of-montana-2026-01/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
