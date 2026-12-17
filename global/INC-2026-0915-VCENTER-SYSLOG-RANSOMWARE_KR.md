# [사고 기록] VMware vCenter Syslog RCE 랜섬웨어 악용 (47개국)

> 한 줄 요약: 7월 말 패치된 vCenter 무인증 RCE(CVE-2026-59310)를 랜섬웨어 조직까지 악용한다고 CISA가 경고. 47개국 361개 IP 침해 확인.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0915-VCENTER-SYSLOG-RANSOMWARE |
| 대상 | VMware vCenter Syslog RCE 랜섬웨어 악용 (47개국) |
| 구분 | 해외 |
| 발생일 | 8월 중순~ |
| 공개일 | 9.15 |
| 유형 | 취약점 대량 악용 |
| 피해 | 47개국 361개 IP 침해 확인, 랜섬웨어 조직 악용 |
| 원인 | vCenter Syslog 경로 조작 RCE(CVE-2026-59310) 미패치 서버 공략 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- Broadcom은 7월 29일 vCenter Syslog 서버의 경로 조작(디렉터리 트래버설) 취약점 CVE-2026-59310을 고치며 긴급 적용을 권고했습니다. 무인증 원격 코드 실행이 됩니다 [보도].
- 8월 중순 APT의 악용이 보고됐고, 9월 CISA가 KEV 항목을 고쳐 랜섬웨어 조직도 악용 중이라고 밝혔습니다 [공식]. 47개국 361개 IP가 침해된 것으로 집계됐습니다 [보도].

## 2. 공격 기법

- 인증 없이 Syslog 서버의 경로 조작 취약점으로 임의 코드를 실행합니다. [보도] ([BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9)](https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs))
- 패치 약 2주 뒤 보안 업체 QUIRSO가 APT 의심 세력의 악용을 보고했고, 공격자는 리버스 SSH 도구로 지속 접근을 확보했습니다. [보도] ([BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9)](https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs))
- CISA는 KEV에 올리며 연방기관에 3일 안에 조치하라고 했고, 이후 주말에 랜섬웨어 악용으로 항목을 갱신했습니다. [공식] ([BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9)](https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs))
- Shadowserver 기준 인터넷에 노출된 vCenter는 450대가 넘습니다. 랜섬웨어 조직명은 밝혀지지 않았습니다. [보도] ([BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9)](https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs))

## 3. 재발 방지 점검 포인트

- **vCenter 패치:** CVE-2026-59310 패치를 적용하고, vCenter 관리·Syslog 포트를 인터넷과 사용자망에서 떼어 냅니다.
- **더 일찍 잡기:** vCenter 어플라이언스의 새 SSH 터널·외부 연결과 낯선 프로세스를 탐지합니다.
- **피해 줄이기:** ESXi·vCenter 백업은 관리망과 분리된 불변 저장소에 두고, 가상머신 일괄 암호화에 대비한 복구 훈련을 합니다.

## 참고 자료

- BleepingComputer, CISA: Critical VMware vCenter RCE flaw now exploited by ransomware gangs (2026.9.15): https://bleepingcomputer.com/news/security/cisa-critical-vmware-vcenter-rce-flaw-now-exploited-by-ransomware-gangs
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
