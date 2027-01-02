# [사고 기록] Foxit (PDF 소프트웨어, 관리 콘솔 Admin Console, 미국)

> 한 줄 요약: 고객사 연동 설정·SAML 자격 증명·Entra 클라이언트 시크릿 유출, 테넌트 100곳 로그인 시도. 관리 콘솔의 테넌트 간 권한 확인 누락.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2027-0101-FOXIT-ADMIN-CONSOLE |
| 대상 | Foxit (PDF 소프트웨어, 관리 콘솔 Admin Console, 미국) |
| 구분 | 해외 |
| 발생일 | 2026.11.24~2026.12.31 |
| 공개일 | 1.1 |
| 유형 | 취약점 악용 |
| 피해 | 고객사 연동 설정·SAML 자격 증명·Entra 클라이언트 시크릿 유출, 테넌트 100곳 로그인 시도 |
| 원인 | 관리 콘솔의 테넌트 간 권한 확인 누락 |
| 피해 규모 | 큼 |
| 공격 비용 | 미상 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 인증·인가 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2027-01-02 |

## 1. 사건 개요

- 2026.11.24: 정찰로 보이는 첫 흔적이 있었습니다. [공식]
- 2026.12.29 14:52(미국 태평양시): 관리 콘솔에서 이상 활동을 탐지했습니다. 이튿날 긴급 패치를 냈습니다. [공식]
- 2026.12.31 07:18~07:34(UTC): 한 IP가 훔친 시크릿으로 테넌트 100곳에 591번 로그인했습니다. [보도]
- 공지는 한국 시간 2027.1.1 오전에 나왔습니다. 피해 고객사 수는 미공개입니다. [공식]

## 2. 공격 기법

- 공격자는 테넌트 간 권한 취약점으로 다른 고객사의 연동 설정과 자격 증명을 읽었습니다. CVE 번호는 없습니다. [공식] ([Foxit, Notice of Coordinated Cyberattack Affecting Foxit Systems (2026.12.31)](https://lifestyle.capitolhilltimes.com/story/1090512/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems/))
- 먼저 Graph 토큰으로 시크릿이 살아 있는지 확인하고, Key Vault·스토리지·Exchange Online 토큰을 받았습니다. [보도] ([The Hacker News, Foxit Confirms Admin Console Breach (2027.1.1)](https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html))
- 패치는 이미 발급된 시크릿을 무효화하지 않습니다. [공식] ([Foxit, Notice of Coordinated Cyberattack Affecting Foxit Systems (2026.12.31)](https://lifestyle.capitolhilltimes.com/story/1090512/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems/))
- 찾아본 곳: Foxit 공지, The Hacker News, HOL.

## 3. 재발 방지 점검 포인트

- **Foxit 이용사:** Entra에서 Foxit 디렉터리 동기화 시크릿을 지우고 12.31 서비스 주체 로그인 기록을 봅니다.
- **외부 앱 권한:** 업체 앱에는 읽기 권한만 주고 시크릿 대신 인증서를 쓰며 접속 IP를 제한합니다.

## 참고 자료

- Foxit, Notice of Coordinated Cyberattack Affecting Foxit Systems (2026.12.31): https://lifestyle.capitolhilltimes.com/story/1090512/foxit-provides-notice-of-coordinated-cyberattack-affecting-foxit-systems/
- The Hacker News, Foxit Confirms Admin Console Breach (2027.1.1): https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html
- HOL, Foxit Admin Console Entra secrets (2027.1.1): https://hol.org/blog/foxit-admin-console-entra-secrets

---
원본: 보안사고 기록 (건별), 2027년
