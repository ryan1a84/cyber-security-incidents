# [사고 기록] JetBrains Cadence (체코)

> 한 줄 요약: IDE 연동 클라우드 GPU 서비스가 알려진 TeamCity 취약점 미패치로 뚫려 AWS 키·백업 유출. 사용자에 비밀값 전면 교체 안내.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0905-JETBRAINS-CADENCE |
| 대상 | JetBrains Cadence (체코) |
| 구분 | 해외 |
| 발생일 | 8.8 |
| 공개일 | 8.28 |
| 유형 | 정보 유출 |
| 피해 | 사용자 정보·AWS 자격증명·서버 전체 백업 유출 |
| 원인 | KEV 등재 TeamCity 취약점 미패치 서버 공략 |
| 피해 규모 | 중간 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- Cadence는 PyCharm 플러그인으로 클라우드 GPU 작업을 돌리는 JetBrains 호스팅 서비스입니다. 8월 8~24일 침해가 있었고, JetBrains는 8월 28일 이를 공개하며 사용자에게 Cadence 실행에 쓴 비밀값을 모두 교체하라고 안내했습니다 [공식].

## 2. 공격 기법

- 공격자는 8월 5일 CISA KEV에 오른 TeamCity 역직렬화 취약점(CVE-2026-63077, CVSS 9.8)으로 Cadence 서버에 인증 없이 들어갔습니다. [공식] ([The Hacker News, Attackers breached JetBrains Cadence (2026.9)](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html))
- JetBrains는 이 서버가 패치돼 있어야 했다고 인정했지만 왜 안 됐는지는 설명하지 않았습니다. [공식] ([The Hacker News, Attackers breached JetBrains Cadence (2026.9)](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html))
- 빠져나간 건 사용자명·실명·이메일·최근 접속 IP, 2024년 서버 전체 백업, 직원 것을 포함한 AWS IAM 자격증명, S3 버킷 파일입니다. [공식] ([The Hacker News, Attackers breached JetBrains Cadence (2026.9)](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html))
- 회사는 서버를 내리고 PyCharm 플러그인 토큰을 전부 무효화했으며, 침해 기간의 실행 결과와 연결 저장소를 신뢰하지 말고 점검하라고 했습니다. [공식] ([The Hacker News, Attackers breached JetBrains Cadence (2026.9)](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html))

## 3. 재발 방지 점검 포인트

- **CI 서버 패치:** KEV에 오른 CI/CD 제품 취약점은 사내 빌드용이 아닌 서비스용 서버까지 기한을 정해 패치합니다.
- **클라우드 키:** 서비스 서버에 장기 IAM 키를 두지 말고 임시 자격증명·최소 권한으로 바꿉니다.
- **백업 보관:** 오래된 서버 전체 백업은 지우거나 암호화해 별도 계정에 둡니다.

## 참고 자료

- The Hacker News, Attackers breached JetBrains Cadence (2026.9.5): https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html
- JetBrains, Security Incident Affecting JetBrains Cadence (2026.8.28, 9.3 갱신): https://blog.jetbrains.com/pycharm/2026/08/cadence-security-incident-august-2026/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
