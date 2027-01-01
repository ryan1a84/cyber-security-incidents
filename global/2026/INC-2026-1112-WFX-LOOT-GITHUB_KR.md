# [사고 기록] wfx-loot GitHub 저장소 인증 정보 탈취 (여러 나라)

> 한 줄 요약: 공개 저장소 8,093곳 악성 커밋, 1,800여 곳에서 실행 흔적. 훔친 개발자·봇 토큰으로 GitHub Actions에 악성코드 삽입.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1112-WFX-LOOT-GITHUB |
| 대상 | wfx-loot GitHub 저장소 인증 정보 탈취 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 11.10 |
| 공개일 | 11.12 |
| 유형 | 공급망 |
| 피해 | 공개 저장소 8,093곳 악성 커밋, 1,800여 곳에서 실행 흔적 |
| 원인 | 훔친 개발자·봇 토큰으로 GitHub Actions에 악성코드 삽입 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 11.10: 뚫린 계정 약 4,800개가 저장소 6만 1,764곳에 시험용 PR을 보내 권한을 확인했습니다. [보도]
- 권한이 있는 곳에는 워크플로·CI 스크립트·npm 설치 훅에 악성코드를 넣었습니다. 끝난 뒤 흔적을 되돌렸습니다. [보도]

## 2. 공격 기법

- GitHub Actions의 취약점이 아니라 살아 있는 토큰을 썼습니다. 토큰을 얻은 방법은 미공개입니다. [보도] ([SecurityWeek, GitHub 저장소 6만 곳 노린 인증 정보 탈취 (2026.11.12)](https://www.securityweek.com/attacker-targets-60000-github-repositories-in-credential-theft-campaign/))
- 악성코드는 GitHub 토큰·저장소 비밀 값·클라우드와 AI 서비스 키를 찾습니다. [보도] ([SecurityWeek, GitHub 저장소 6만 곳 노린 인증 정보 탈취 (2026.11.12)](https://www.securityweek.com/attacker-targets-60000-github-repositories-in-credential-theft-campaign/))
- 찾아본 곳: SecurityWeek(Aikido·StepSecurity·SafeDep 인용).

## 3. 재발 방지 점검 포인트

- **토큰:** 개인·봇 토큰의 권한과 기한을 줄이고 안 쓰는 토큰을 없앱니다.
- **워크플로:** 11월 이후 워크플로 파일이 바뀌었다가 되돌려진 기록을 찾습니다.

## 참고 자료

- SecurityWeek, GitHub 저장소 6만 곳 노린 인증 정보 탈취 (2026.11.12): https://www.securityweek.com/attacker-targets-60000-github-repositories-in-credential-theft-campaign/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
