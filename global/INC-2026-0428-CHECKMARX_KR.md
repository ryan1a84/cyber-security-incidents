# [사고 기록] Checkmarx KICS 2차 변조·Bitwarden CLI npm (이스라엘)

> 한 줄 요약: 정리 못 한 자격증명으로 재침투, KICS·확장 재변조와 Bitwarden CLI npm 감염. 5월에는 Jenkins 플러그인도 변조.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0428-CHECKMARX |
| 대상 | Checkmarx KICS 2차 변조·Bitwarden CLI npm (이스라엘) |
| 구분 | 해외 |
| 발생일 | 4.22 |
| 공개일 | 4.22 |
| 유형 | 공급망 |
| 피해 | KICS 도커 이미지·확장·Jenkins 플러그인 변조, GitHub 저장소 데이터 탈취 |
| 원인 | Trivy 사고로 털린 자격증명으로 GitHub 재침투 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 계정·키 사용 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1078 Valid Accounts (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 3월 Trivy 공급망 사고로 털린 자격증명 때문에 Checkmarx GitHub 환경이 뚫렸고, 4월 22일 2차로 KICS 도커 이미지·GitHub Action·VS Code 확장이 다시 변조됐습니다 [공식]. 이 과정에서 Bitwarden CLI npm 패키지도 감염됐습니다 [보도]. 2차 변조는 당일 Socket이 공개하고 회사가 고객에게 알렸습니다.

## 2. 공격 기법

- 3월 23일 Trivy 사고에서 훔친 자격증명으로 Checkmarx GitHub에 들어가 OpenVSX 플러그인 2개·GitHub Actions 워크플로 2개를 변조하고, Action 버전 태그 수십 개를 악성코드로 돌려놨습니다. [보도] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))
- 회사가 자격증명을 교체했지만 공격자는 접근을 유지하거나 되찾았고, 4월 22일 KICS DockerHub 이미지·GitHub Action·VS Code 확장으로 2차 악성코드를 배포했습니다. [보도] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))
- 2차 공격은 Bitwarden CLI npm 패키지 감염으로 이어졌습니다. [보도] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))
- 4월 28일 회사는 3월 30일 GitHub 저장소에서 데이터가 빠져나갔다고 확인했습니다. [공식] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))
- 5월 9일에는 3월 사고 때 얻은 접근 권한으로 Jenkins AST 플러그인 변조판(2026.5.09)이 Jenkins 마켓플레이스에 올라와 5월 10일까지 배포됐습니다. [공식] ([Checkmarx, Update: Ongoing Checkmarx Supply Chain Security Incident (2026.7.6 갱신)](https://checkmarx.com/blog/checkmarx-security-update-april-22/))
- Lapsus$는 소스코드·직원 DB·API 키가 담겼다는 96GB 자료를 공개했습니다. [주장] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))

## 3. 재발 방지 점검 포인트

- **CI/CD 자격증명:** 사고 뒤 토큰·키를 전부 폐기하고 남은 접근 경로(앱 설치, 배포 키)를 다시 확인합니다.
- **배포 무결성:** Action은 태그 대신 커밋 해시로 고정하고, 이미지·확장 배포에 서명 검증을 겁니다.
- **피해 줄이기:** 개발 PC·CI 러너의 비밀값을 최소화하고 외부 전송을 감시합니다.

## 참고 자료

- SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29): https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/
- Checkmarx, Update: Ongoing Checkmarx Supply Chain Security Incident (2026.7.6 갱신): https://checkmarx.com/blog/checkmarx-security-update-april-22/
- Socket, Malicious Checkmarx Artifacts Found in Official KICS Docker Repository and Code Extensions (2026.4.22): https://socket.dev/blog/checkmarx-supply-chain-compromise

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
