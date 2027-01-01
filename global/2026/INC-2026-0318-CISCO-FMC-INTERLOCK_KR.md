# [사고 기록] Cisco Secure FMC 제로데이 CVE-2026-20131 악용 Interlock 랜섬웨어 (여러 나라)

> 한 줄 요약: Interlock 랜섬웨어 조직이 Cisco 방화벽 관리 서버 제로데이를 공개 36일 전부터 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0318-CISCO-FMC-INTERLOCK |
| 대상 | Cisco Secure FMC 제로데이 CVE-2026-20131 악용 Interlock 랜섬웨어 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 1.26 |
| 공개일 | 3.18 |
| 유형 | 랜섬웨어 |
| 피해 | 방화벽 관리 서버 root 원격 실행, 공개 36일 전부터 악용 |
| 원인 | FMC 무인증 원격 코드 실행 제로데이 |
| 피해 규모 | 작음 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 아마존 위협 인텔리전스팀이 3월 18일 Interlock 랜섬웨어 조직의 Cisco Secure Firewall Management Center(FMC) 제로데이 악용을 공개했습니다 [공식].
- Cisco는 3월 4일 이 취약점(CVE-2026-20131)을 공개했고, 악용은 그보다 앞선 1월 26일부터였습니다 [공식]. 피해 기관 수는 공개되지 않았습니다.

## 2. 공격 기법

- CVE-2026-20131은 인증 없이 root 권한으로 원격 코드를 실행할 수 있는 FMC 취약점입니다. [공식] ([AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))
- 아마존은 Cisco 공개 뒤 허니팟(MadPot) 기록을 뒤져 1월 26일 악용 시도를 찾았고, 공격자 스테이징 서버 설정 실수로 도구 모음이 드러났습니다. [공식] ([AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))
- 침투 뒤에는 PowerShell 정찰 스크립트, JavaScript·Java 원격 접속 트로이목마, 메모리 상주 Java 웹셸, 5분마다 로그를 지우는 HAProxy 중계 서버를 썼습니다. [공식] ([AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))
- ConnectWise ScreenConnect, Volatility, Certify도 함께 쓰였고 Interlock 랜섬노트와 Tor 협상 페이지가 확인됐습니다. [공식] ([AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))

## 3. 재발 방지 점검 포인트

- **보안 장비 관리면:** FMC 관리 인터페이스를 인터넷에 열지 말고 관리망 안에서만 접근하게 합니다.
- **제로데이 대비:** 패치 공개 즉시 적용하고, 공개 이전 기간까지 거슬러 웹셸·새 계정·원격 접속 도구 설치 흔적을 찾습니다.
- **로그 보존:** 장비 로그를 외부 수집 서버로 실시간 전송해 공격자가 지워도 남게 합니다.

## 참고 자료

- AWS Security Blog, Amazon threat intelligence teams identify Interlock ransomware campaign targeting enterprise firewalls (2026.3.18): https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
