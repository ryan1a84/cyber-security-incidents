# [사고 기록] TeamUpdraft 고객 DB → UpdraftCentral 키로 워드프레스 사이트 백도어 (여러 나라)

> 한 줄 요약: UpdraftPlus 개발사 고객 DB에서 원격관리 키가 털려 워드프레스 사이트에 관리자 계정·백도어 설치. 개발사 침투 경로 미공개.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1019-TEAMUPDRAFT-UPDRAFTCENTRAL |
| 대상 | TeamUpdraft 고객 DB → UpdraftCentral 키로 워드프레스 사이트 백도어 (여러 나라) |
| 구분 | 해외 |
| 발생일 | 10.17 |
| 공개일 | 10.19 |
| 유형 | 공급망 |
| 피해 | 원격관리 키 탈취, 최대 약 40만 사이트 노출·백도어 플러그인 99종 |
| 원인 | 개발사 사이트 침해로 원격관리 연결 키 탈취·악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 계정·키·세션 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요

- 워드프레스 백업 플러그인 UpdraftPlus 개발사 TeamUpdraft가 10월 17~18일 주말 teamupdraft.com 무단 접근을 공지했습니다 [공식].
- 고객·결제 정보, 주문 이력, 비밀번호 해시, 2단계 인증 설정, UpdraftCentral·UpdraftVault·UpdraftClone 연결 키가 든 고객 DB에 접근된 것으로 봅니다 [공식].
- UpdraftPlus 사이트의 약 10%가 UpdraftCentral·Migrator 키를 써 최대 약 40만 사이트가 노출됐고, Patchstack은 백도어 플러그인 99종 이상을 확인했습니다 [보도].

## 2. 공격 기법

- TeamUpdraft 사이트에 어떻게 들어왔는지는 공개되지 않았습니다. [보도] ([BleepingComputer, Stolen UpdraftCentral keys used to backdoor WordPress sites (2026.10.20)](https://bleepingcomputer.com/news/security/stolen-updraftcentral-keys-used-to-backdoor-wordpress-sites))
- 공격자는 10월 18일부터 훔친 연결 키로 UpdraftCentral 원격관리 채널에 서명된 명령을 보내 연결된 사이트에서 코드를 실행했습니다. [보도] ([BleepingComputer, Stolen UpdraftCentral keys used to backdoor WordPress sites (2026.10.20)](https://bleepingcomputer.com/news/security/stolen-updraftcentral-keys-used-to-backdoor-wordpress-sites))
- 백도어 플러그인은 'Site Health Cache' 같은 유지보수 도구로 위장했습니다. 변종에 따라 최고 관리자를 새로 만들거나, 목록에는 편집자로 보이지만 `manage_options`·`install_plugins` 권한을 더한 계정을 만들었습니다. [보도] ([Patchstack, UpdraftCentral key compromise used to plant WordPress backdoors (2026.10.19)](https://patchstack.com/articles/updraftcentral-key-compromise-wordpress-backdoors/), [Nethemba, UpdraftCentral backdoor analysis (2026.10.19)](https://nethemba.com/updraftcentral-backdoor-analysis/))
- 클라우드 키를 지우려던 1.26.12 업데이트는 버그로 키를 지우지 못해 1.26.13을 다시 내놨습니다. [보도] ([BleepingComputer, Stolen UpdraftCentral keys used to backdoor WordPress sites (2026.10.20)](https://bleepingcomputer.com/news/security/stolen-updraftcentral-keys-used-to-backdoor-wordpress-sites))

## 3. 재발 방지 점검 포인트

- **원격관리 키:** 외부 원격관리 서비스에 준 사이트 연결 키는 주기적으로 바꾸고, 쓰지 않는 연결은 끊습니다.
- **더 일찍 잡기:** 워드프레스 관리자 계정 생성, 편집자 계정의 권한 추가, 새 플러그인 설치를 경보로 받습니다.
- **공급사 침해 대응:** 공급사가 침해를 알리면 연결 키 폐기·자격증명 교체를 바로 할 수 있는 절차를 둡니다.

## 참고 자료

- BleepingComputer, Stolen UpdraftCentral keys used to backdoor WordPress sites (2026.10.20): https://bleepingcomputer.com/news/security/stolen-updraftcentral-keys-used-to-backdoor-wordpress-sites
- Patchstack, UpdraftCentral key compromise used to plant WordPress backdoors (2026.10.19): https://patchstack.com/articles/updraftcentral-key-compromise-wordpress-backdoors/
- Nethemba, UpdraftCentral backdoor analysis (2026.10.19): https://nethemba.com/updraftcentral-backdoor-analysis/

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
