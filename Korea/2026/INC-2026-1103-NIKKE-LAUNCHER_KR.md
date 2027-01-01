# [사고 기록] 승리의 여신: 니케 PC 런처

> 한 줄 요약: 일부 PC에 원격제어 악성코드. CDN JS 변조, 무결성 검증 없음(3.6).

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-1103-NIKKE-LAUNCHER |
| 대상 | 승리의 여신: 니케 PC 런처 |
| 구분 | 국내 게임 |
| 발생일 | 9.27 |
| 공개일 | 11.3 |
| 유형 | - |
| 피해 | 일부 PC에 원격제어 악성코드 |
| 원인 | CDN JS 변조, 무결성 검증 없음(3.6) |
| 피해 규모 | 큼 |
| 공격 비용 | 중간 |
| 최초 침투 경로 (공격자 관점) | 협력사·클라우드 경유 |
| 무너진 통제 (실무 관점) | 배포 무결성 |
| ATT&CK 초기 침투 | T1199 Trusted Relationship (추정 매핑) |
| 근거 | [보도. 회사 인정] |
| 기록 기준일 | 2026-12-30 |

## 1. 사건 개요 (보고서 3.6 니케 PC 런처 (게임 배포 경로 공급망))

- **경과:**
  - 9월 27일: 퍼블리셔 레벨 인피니트의 CDN에 있는 런처용 JS 파일 4개가 약 1분 사이에 한꺼번에 변조됐습니다 [보도].
  - 11월 3일: 이용자 커뮤니티의 외부 제보로 드러났습니다.
  - 11월 5일: 레벨 인피니트가 변조를 인정하고 사과했으며, 외부 로드 파일 무결성 검증과 런처 권한 최소화를 재발 방지책으로 내놨습니다 [공식].
  피해 규모는 공개되지 않았습니다.
- **감염 흐름 [보도, 연구자 리포트·BleepingComputer]:**
  1. 런처는 내장 브라우저(embedded browser)에 JS 브리지를 연결한 구조로, 실행할 때마다 CDN의 웹 리소스를 불러옵니다.
  2. 변조된 JS가 난독화된 주소로 외부 로더 스크립트를 불러옵니다.
  3. 로더가 런처의 네이티브 파일 다운로드 함수로 2단계 파일을 받아 로그 폴더에 저장·실행한 뒤 지웁니다.
  4. 최종 페이로드는 LuaJIT 바이트코드 원격제어 악성코드(K2F)로, 런처에 내장된 Lua 런타임에서 실행돼 디스크에 별도 실행 파일을 만들지 않습니다. C2 통신도 런처 브라우저를 거칩니다.
- **피해 기능 [보도]:**
  - 원격 명령 실행, 화면 캡처
  - 탈취 대상: 니케 계정, 브라우저 저장 비밀번호·쿠키(앱 바운드 암호화 우회), SSH·클라우드·GitHub 등 자격증명, 지갑 확장 28종
  - 지속성 확보(persistence): COM 하이재킹
  - 권한: 런처가 관리자 권한으로 실행돼 악성코드도 관리자 권한을 그대로 얻었습니다.
- **풀리지 않은 점:**
  - 회사는 외부 스크립트 도메인이 제3자에게 탈취됐다고 설명했습니다 [공식].
  - 연구자는 그 도메인이 만료 뒤 재등록됐고 원래 스크립트에는 참조가 없었다며, CDN 쓰기 권한 탈취가 별도로 있었다고 봅니다 [보도].
  - CDN 쓰기 권한을 어떻게 얻었는지는 확인되지 않았습니다.
- **막지 못한 이유 [추정]:**
  - 원격 JS에 서명·SRI 검증이 없었습니다.
  - 웹 페이지에서 파일 다운로드·실행 기능(JS 브리지)을 호출할 수 있었습니다.
  - 런처가 관리자 권한으로 실행됐습니다.
  - CDN 원본 파일 변조 모니터링이 없었습니다.
- 게임 클라이언트·런처가 원격에서 받아 실행하는 리소스는 서명·해시 검증 없이는 그대로 공격 경로가 됩니다.

### 연쇄 피해·후속 공지

- 11.5: 레벨 인피니트가 공식 사과하며 9.27 일부 게임 서비스 도메인이 탈취돼 런처가 내려받는 CDN 스크립트 4개가 변조됐고 10.30부터 이용자 PC에 악성코드가 유입됐다고 밝혔습니다. 11.4 정오까지 보안 패치를 마쳤고 11.5 PC 클라이언트에 자동 검사·제거 기능을 넣었습니다. [보도]
- 12.27: 레벨 인피니트는 런처가 쓰는 도메인 하나가 자사 관리 밖에 있다고 인정하고 사과했습니다. 연구자가 12.26 경고했습니다. 변조나 악성코드 배포는 확인되지 않았다고 했습니다. [보도]

## 2. 공격 기법

- 변조 JS 로더는 insightjs[.]com을 주 도메인, insightjs[.]org를 예비로 썼습니다. [보도] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- 2단계 LuaJIT 페이로드 이름은 insight.bundle이었습니다. [보도] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- 런처를 닫아도 남는 악성 DLL(platform_experience_helper.dll) 설치 명령이 있었습니다. [보도] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- 설치 폴더 debug.log의 k2f_chan 문자열이 Lua 에이전트 실행 흔적입니다. [보도] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- 10월 24일부터 일부 PC에서 악성코드가 실제로 실행된 것으로 확인됐습니다. [보도] ([MTN, 시프트업 니케 해킹 의혹 확산 (2026.11.4)](https://news.mtn.co.kr/article/2026110410574629035))
- 독립 연구자 MotherSphere의 GitHub 보고서로 드러났고, 11월 4일 02:30 수정본이 배포됐습니다. [보도] ([BleepingComputer, NIKKE launcher hacked (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- 심층 분석: [deep/INC-2026-1103-NIKKE-LAUNCHER_DEEP_KR.md](../../deep/2026/INC-2026-1103-NIKKE-LAUNCHER_DEEP_KR.md)

## 3. 재발 방지 점검 포인트

- **런처 원격 JS:** CDN에서 받은 JS는 서명·해시 검증을 통과해야 실행합니다.
- **CDN 원본 파일:** 런처용 JS 해시 변경을 감시해 외부 제보 전에 잡습니다.
- **런처 실행 권한:** 런처가 관리자 권한 없이 실행되게 바꿉니다.
- 개발·운영·경영별 권고: [심층 분석 6장](../../deep/2026/INC-2026-1103-NIKKE-LAUNCHER_DEEP_KR.md#6-탐지재발-방지-권고)

## 참고 자료

- MTN, 니케 해킹 의혹 (2026.11.4): https://news.mtn.co.kr/article/2026110410574629035
- BleepingComputer, NIKKE launcher hacked (2026.11.4): https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/
- 게임메카, Nikke PC launcher hacking official apology, please conduct inspections and security measures (2026.11.5): https://www.gamemeca.com/en/view.php?gid=1782993
- 사건사고 정리, 니케 PC 런처 접속처가 관리 밖 (2026.12.27): https://www.jikenjiko-hukabori.com/article/post-543755.html

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 2장·3.8·4.5
