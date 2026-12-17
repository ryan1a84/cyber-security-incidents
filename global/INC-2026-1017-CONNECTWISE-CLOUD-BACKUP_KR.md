# [사고 기록] ConnectWise Cloud Backup → M365 테넌트 (여러 나라)

> 한 줄 요약: M365 테넌트 최소 162곳 침해(Huntress), 2,250곳 이상 표적. 고객이 승인한 백업 앱 시크릿으로 테넌트 직접 인증, MFA 안 걸리는 경로.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1017-CONNECTWISE-CLOUD-BACKUP |
| 대상 | ConnectWise Cloud Backup → M365 테넌트 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 10.13~10.15 |
| 공개일 | 10.17 |
| 유형 | 공급망 |
| 피해 | M365 테넌트 최소 162곳 침해(Huntress), 2,250곳 이상 표적 |
| 원인 | 고객이 승인한 백업 앱 시크릿으로 테넌트 직접 인증, MFA 안 걸리는 경로 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 협력사·클라우드 접근 |
| ATT&CK 초기 침투 | T1199 (추정) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- ConnectWise가 10월 17일 05:01 UTC Cloud Backup(옛 SkyKick) 서비스를 멈췄고, 같은 날 관리자들이 M365 테넌트 무단 접근을 신고했습니다 [공식].
- Huntress 기준 최소 162개 테넌트가 침해됐고, 공격자가 노린 테넌트는 2,250곳이 넘는다고 보도됐습니다(침해 확정 수 아님) [보도].
- 10월 13~14일 스크립트 로그인 시도가 있었고, 10월 15일 Microsoft가 같은 IP의 무단 인증 시도를 봤습니다 [보도].

## 2. 공격 기법

- 공격자는 Cloud Backup 앱의 시크릿으로 앱 자체로 직접 인증했습니다. 사용자 로그인이 아니어서 MFA가 걸리지 않았습니다. [보도] ([BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17)](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/))
- 앱에 이미 승인된 권한으로 메일·OneDrive·SharePoint·Teams에 접근했습니다. [보도] ([BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17)](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/))
- 약 50개 테넌트에서 앱이 스스로 Exchange 관리자 역할을 붙였고, 한 곳에선 전역 관리자까지 얻었습니다. [보도] ([BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17)](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/))
- 벤더 시크릿을 어떻게 얻었는지는 밝혀지지 않았습니다. [보도] ([BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17)](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/))
- FBI 경보 보도는 이 공격을 ARTEX 사례로 꼽았습니다. [보도] ([BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks (2026.11.15)](https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/))

## 3. 재발 방지 점검 포인트

- **승인 앱 권한:** 서드파티 앱의 Directory.ReadWrite.All 같은 넓은 권한을 걷어내고 필요한 범위만 줍니다.
- **서비스 주체 감시:** 서비스 주체 로그인과 새 시크릿·역할 부여를 바로 알립니다.
- **차단 순서:** 앱 비활성화만으론 기존 토큰이 남으니 토큰·시크릿까지 폐기합니다.

## 참고 자료

- BleepingComputer, Hackers breach Microsoft 365 tenants via ConnectWise supply-chain attack (2026.10.17): https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-365-tenants-via-connectwise-supply-chain-attack/
- BleepingComputer, FBI warns ARTEX AI hacking tool is powering global cyberattacks (2026.11.15): https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
