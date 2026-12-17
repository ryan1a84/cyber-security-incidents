# [사고 기록] Warlock 랜섬웨어 SharePoint 악용 (포르투갈어·스페인어권 여러 나라)

> 한 줄 요약: 수도·통신·지방정부·대학을 노린 Warlock 랜섬웨어. 미패치 SharePoint ToolShell로 들어와 EDR 무력화 후 GPO로 배포.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1002-WARLOCK-SHAREPOINT |
| 대상 | Warlock 랜섬웨어 SharePoint 악용 (포르투갈어·스페인어권 여러 나라) |
| 구분 | 해외 |
| 발생일 | 7.22 |
| 공개일 | 10.2 |
| 유형 | 랜섬웨어 |
| 피해 | 수도·통신·지방정부·대학 침투, 33대 이상에 랜섬웨어 |
| 원인 | 온프레미스 SharePoint ToolShell 취약점 악용, 웹셸 설치 |
| 피해 규모 | 큼 |
| 공격 비용 | 낮음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- 시만텍·카본블랙이 Warlock 랜섬웨어 개발 조직(Longlegs)의 최근 침투를 공개했습니다. 피해 조직은 수도 사업자, 통신사, 지방정부 기관, 대학입니다 [보도].
- 최근 두 달 활동은 유럽·아프리카·중남미의 포르투갈어·스페인어권 국가에 몰렸고, 피해 조직 이름은 밝히지 않았습니다 [보도].
- 한 침투에서는 7월 22일 첫 접근 뒤 7월 31일 최소 33대에서 랜섬웨어를 실행했습니다 [보도].

## 2. 공격 기법

- 온프레미스 SharePoint의 ToolShell 체인(CVE-2025-49704·49706·53770·53771)을 악용해 웹셸을 심었습니다. [보도] ([BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2)](https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/))
- 약 2시간 만에 40대 이상에서 보안 제품을 끄는 EDR 킬러를 돌렸고, 일부 공격에선 취약한 서명 드라이버(K7RKScan, CVE-2025-1055)를 쓰는 BYOVD를 썼습니다. [보도] ([BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2)](https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/))
- NetExec으로 AD 정찰·패스워드 스프레이·원격 명령 실행을 했고, VS Code Insiders를 서비스로 설치해 터널 기능으로 원격 접속을 유지했습니다. [보도] ([BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2)](https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/))
- 랜섬웨어를 도메인 SYSVOL 공유에 올려 로그온 스크립트·그룹 정책(GPO)으로 퍼뜨렸습니다. [보도] ([BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2)](https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/))

## 3. 재발 방지 점검 포인트

- **SharePoint:** 온프레미스 SharePoint의 ToolShell 패치 적용 여부와 웹셸 흔적을 점검하고 외부 노출을 줄입니다.
- **EDR 무력화:** 취약 드라이버 차단 목록과 EDR 변조 방지 설정을 켜고, 여러 단말에서 동시에 보안 에이전트가 꺼지면 경보를 띄웁니다.
- **배포 경로:** SYSVOL·GPO 변경과 VS Code 터널 같은 원격 터널 실행을 탐지 규칙에 넣습니다.

## 참고 자료

- BleepingComputer, Warlock ransomware breach SharePoint in water, telecom operator attacks (2026.10.2): https://www.bleepingcomputer.com/news/security/warlock-ransomware-breach-sharepoint-in-water-telecom-operator-attacks/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
