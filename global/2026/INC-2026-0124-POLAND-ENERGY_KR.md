# [사고 기록] 폴란드 재생에너지 발전소·열병합발전소 (폴란드)

> 한 줄 요약: 풍력·태양광 30여 곳과 열병합발전소에 와이퍼 공격. 취약한 FortiGate 경유.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0124-POLAND-ENERGY |
| 대상 | 폴란드 재생에너지 발전소·열병합발전소 (폴란드) |
| 구분 | 해외 |
| 발생일 | 2025.12.29 |
| 공개일 | 1.24 |
| 유형 | 파괴 공격(와이퍼) |
| 피해 | 재생에너지 30여 곳 원격제어 상실, RTU 펌웨어 손상 |
| 원인 | 취약한 FortiGate 경유, 2FA 없는 계정·기본 비밀번호 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음(추정) |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 2025년 12월 29일 폴란드 풍력·태양광 발전소 30여 곳, 약 50만 가구에 열을 공급하는 열병합발전소, 제조사 한 곳이 동시에 파괴형 공격을 받았습니다 [공식]. 전력 생산과 열 공급은 멈추지 않았습니다.

## 2. 공격 기법

- 재생에너지 변전설비에선 RTU·로컬 HMI·보호계전기·통신장비까지 닿아 RTU 펌웨어를 손상시키고 시스템 파일을 지운 뒤 와이퍼를 실행했습니다. [공식] ([CERT Polska, 에너지 부문 사고 보고서(2025.12.29 공격) (2026.1)](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/))
- 이 때문에 발전소들이 배전망 운영사와의 통신·원격제어를 잃었지만 발전은 계속됐습니다. [공식] ([CERT Polska, 에너지 부문 사고 보고서(2025.12.29 공격) (2026.1)](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/))
- 열병합발전소에선 오래 잠복하며 운영 정보를 빼낸 뒤 특권 계정으로 와이퍼를 배포했지만 EDR이 막았습니다. [공식] ([CERT Polska, 에너지 부문 사고 보고서(2025.12.29 공격) (2026.1)](https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/))
- 초기 침투는 취약한 Fortinet FortiGate 장비였고, 열병합발전소에선 2단계 인증이 없는 계정을 썼습니다. [보도] ([The Hacker News, CERT Polska Details Coordinated Cyber Attacks on 30+ Wind and Solar Farms (2026.1)](https://thehackernews.com/2026/01/poland-attributes-december-cyber.html))
- Hitachi Energy는 피해 RTU560이 취약한 방화벽 뒤에서 구버전 펌웨어·기본 비밀번호로 운영됐다고 밝혔습니다. [보도] ([The Hacker News, CERT Polska Details Coordinated Cyber Attacks on 30+ Wind and Solar Farms (2026.1)](https://thehackernews.com/2026/01/poland-attributes-december-cyber.html))
- CERT Polska는 Static Tundra(Berserk Bear) 계열과 겹친다고 봤고, ESET은 와이퍼(DynoWiper)를 근거로 Sandworm과 연결했습니다. [보도] ([BleepingComputer, Sandworm hackers linked to failed wiper attack on Poland's energy systems (2026.1)](https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/))

## 3. 재발 방지 점검 포인트

- **경계 장비:** 발전소·변전소 VPN 장비(FortiGate 등)를 최신 펌웨어로 유지하고 관리 화면을 인터넷에 열지 않습니다.
- **OT 계정:** RTU·HMI 기본 비밀번호를 바꾸고 원격 접속 계정 전부에 MFA를 겁니다.
- **복구 대비:** RTU 펌웨어·설정 백업과 현장 수동 운전 절차를 마련합니다.

## 참고 자료

- CERT Polska, 에너지 부문 사고 보고서(2025.12.29 공격) (2026.1): https://cert.pl/en/posts/2026/01/incident-report-energy-sector-2025/
- The Hacker News, CERT Polska Details Coordinated Cyber Attacks on 30+ Wind and Solar Farms (2026.1): https://thehackernews.com/2026/01/poland-attributes-december-cyber.html
- BleepingComputer, Sandworm hackers linked to failed wiper attack on Poland's energy systems (2026.1): https://www.bleepingcomputer.com/news/security/sandworm-hackers-linked-to-failed-wiper-attack-on-polands-energy-systems/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
