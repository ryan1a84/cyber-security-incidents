# [사고 기록] Cisco Secure Firewall ASA·FTD 제로데이 CVE-2026-131524 (여러 나라)

> 한 줄 요약: VPN 방화벽 root 권한 탈취, 피해 기관 수 미공개. VPN 웹 서버의 무인증 원격 코드 실행(CVSS 10.0).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1215-CISCO-ASA-FTD-ZERODAY |
| 대상 | Cisco Secure Firewall ASA·FTD 제로데이 CVE-2026-131524 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 2026.11 악용 인지 |
| 공개일 | 12.16 |
| 유형 | 취약점 대량 악용 |
| 피해 | VPN 방화벽 root 권한 탈취, 피해 기관 수 미공개 |
| 원인 | VPN 웹 서버의 무인증 원격 코드 실행(CVSS 10.0) |
| 피해 규모 | 큼 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [공식·보도] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- Cisco가 12월 16일 ASA·FTD 방화벽의 VPN 웹 서버 취약점 CVE-2026-131524(CVSS 10.0)가 실제 공격에 쓰였다고 공개했습니다. 악용 사실은 11월에 알았다고 했습니다. [공식]
- 원격 접속 VPN을 켠 장비가 대상이며, ASA 133개·FTD 60개 버전이 영향을 받습니다. 공격자와 피해 기관 수는 밝히지 않았습니다. [보도]
- 수정 코드는 9월 16일 보안 강화 릴리스에 이미 들어 있었지만 당시에는 CVE가 따로 공개되지 않았습니다. CISA는 KEV에 올리고 침해 흔적 점검을 요구했습니다. [보도]

## 2. 공격 기법

- SSL VPN이나 클라이언트 서비스를 켠 IKEv2 원격 접속 VPN 구성에서, 로그인 없이 웹 서버로 요청을 보내 root 권한으로 코드를 실행하거나 장비를 멈출 수 있습니다. [보도] ([The Hacker News, Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls (2026.12)](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html))
- 우회 조치는 없고, 업데이트해도 이미 들어온 침입 흔적은 지워지지 않습니다. [보도] ([The Hacker News, Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls (2026.12)](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html))
- 찾아본 곳: Cisco 권고, The Hacker News.

## 3. 재발 방지 점검 포인트

- **보안 강화 릴리스도 패치로 취급:** CVE가 붙지 않은 보안 강화 릴리스도 외부에 노출된 VPN 장비에는 바로 적용합니다.
- **장비 침해 점검:** 11월 이후 미패치 상태로 노출됐던 장비는 구성 변경, 계정, 메모리 덤프까지 점검한 뒤 자격증명을 바꿉니다.

## 참고 자료

- The Hacker News, Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls (2026.12.16): https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html
- Cisco, cisco-sa-asaftd-vpn-rce-r4rHZ4QV (2026.12.16): https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce-r4rHZ4QV

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
