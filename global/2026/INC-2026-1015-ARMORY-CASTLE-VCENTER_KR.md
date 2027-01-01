# [사고 기록] BeyondTrust → vCenter 제로데이 체인 Armory Castle (여러 나라)

> 한 줄 요약: 피해 조직 수·업종 미공개. 원격지원 장비 제로데이로 들어가 vCenter 인증 우회 제로데이까지 연쇄.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1015-ARMORY-CASTLE-VCENTER |
| 대상 | BeyondTrust → vCenter 제로데이 체인 Armory Castle (여러 나라) |
| 구분 | 해외 |
| 발생일 | 9월 초 |
| 공개일 | 10.15 |
| 유형 | 침해 캠페인 |
| 피해 | 피해 조직 수·업종 미공개 |
| 원인 | 원격지원 장비 제로데이 → 자격증명 탈취 → vCenter 인증 우회 제로데이 |
| 피해 규모 | 작음 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 (추정) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 10월 15일 보고서로 중국 연계 첩보 그룹 Armory Castle(옛 UNC5221)이 BeyondTrust Remote Support 제로데이(CVE-2026-102764)를 악용한 사실이 공개됐습니다 [보도].
- 11월 19일 VMware가 같은 그룹이 쓴 vCenter 인증 우회 제로데이(CVE-2026-123890)를 공개했습니다. 포렌식으로 확인된 악용은 9월 초부터입니다 [보도].
- 피해 조직 수와 업종은 공개되지 않았습니다.

## 2. 공격 기법

- BeyondTrust Remote Support 장비를 제로데이로 뚫은 뒤 자격증명과 시크릿을 훔쳐 내부 정찰에 썼습니다. [보도] ([Dark Reading, China's 'Armory Castle' Lays Siege to VMware vCenter Zero-Day (2026.11.20)](https://www.darkreading.com/cyberattacks-data-breaches/china-armory-castle-vmware-vcenter-zero-day))
- Nmap으로 VMware 포트를 찾고 EDR이 없는 내부 리눅스 어플라이언스에 웹셸(SLIMSAVAGE·CAGEMATCH)을 심어 root를 얻었습니다. [보도] ([The Cyber Express, ARMORY CASTLE Uses A VCenter Zero-Day After CVE-2026-102764 (2026.11.20)](https://thecyberexpress.com/armory-castle-unc5221/))
- vCenter SRP 인증이 예측 가능한 UUIDv1 시간값을 써서, 공격자는 세션 키를 얻어 인증 없이 관리자 세션을 만들었습니다. [보도] ([Dark Reading, China's 'Armory Castle' Lays Siege to VMware vCenter Zero-Day (2026.11.20)](https://www.darkreading.com/cyberattacks-data-breaches/china-armory-castle-vmware-vcenter-zero-day))
- BONESAW 도구로 vCenter 디렉터리 DB와 SAML 서명키를 빼 SSO 관리자 계정을 만들고 Golden SAML로 MFA를 우회했습니다. 이후 ESXi와 게스트 VM 디스크의 NTDS까지 가져갔습니다. [보도] ([The Cyber Express, ARMORY CASTLE Uses A VCenter Zero-Day After CVE-2026-102764 (2026.11.20)](https://thecyberexpress.com/armory-castle-unc5221/))

## 3. 재발 방지 점검 포인트

- **원격지원 장비:** BeyondTrust Remote Support를 BT26-05 이상으로 올리고 관리 화면 노출을 줄입니다.
- **vCenter:** vCenter 관리 포트(2012 등)를 관리망 안에서만 열고 CVE-2026-123890 패치를 적용합니다.
- **EDR 사각지대:** EDR이 없는 리눅스 어플라이언스의 SUID 변경과 새 웹셸을 따로 점검합니다.

## 참고 자료

- Dark Reading, China's 'Armory Castle' Lays Siege to VMware vCenter Zero-Day (2026.11.20): https://www.darkreading.com/cyberattacks-data-breaches/china-armory-castle-vmware-vcenter-zero-day
- The Cyber Express, ARMORY CASTLE Uses A VCenter Zero-Day After CVE-2026-102764 (2026.11.20): https://thecyberexpress.com/armory-castle-unc5221/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
