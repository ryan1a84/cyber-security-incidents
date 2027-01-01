English: [DETECTION_EN.md](DETECTION_EN.md)

# 침투 경로별 탐지 포인트

> 기준일 2026-12-30. 24개 항목, 조건 97개. 저장소의 실제 사고를 예로 연결했습니다.

- `[원문]` 당국·제품 공급사·보안업체 글이 제시한 탐지 방법입니다. 출처를 붙였습니다.
- `[제안]` 기록의 원인을 바탕으로 이 저장소가 제안하는 조건입니다(97개 중 44개). **실제 환경에서 검증하지 않았습니다.** 숫자는 시작값이니 자사 평소 수치로 바꿔 쓰세요.
- ATT&CK 번호는 이 저장소의 매핑입니다.
- 사고 예는 공개일 최신순입니다.

## 어떤 항목부터 볼지

| 상황 | 먼저 볼 항목 |
|---|---|
| 회원 정보를 조회하는 웹·앱 운영 | W1, W2, A1 |
| Windows IIS 서버가 외부에 열림 | W5, W4 |
| VPN·방화벽·가상화 장비 운영 | W7, A6 |
| 외부 업체가 원격으로 유지보수 | C1, C5 |
| 온라인 결제 페이지 운영 | C3 |
| 자체 개발·CI 운영 | C4, A3 |
| 게임 서비스 운영 | G1, G2, A1 |
| 침투 경로를 아직 모르는 사고 대응 | P1, P2, P3 |

## 웹·API 직접 공략

### W1. 남의 정보 순차·대량 조회 (IDOR, 과다 응답)

- **로그:** API 게이트웨이·웹 접속 로그. 로그인 ID, 조회 대상 ID, 응답 크기가 함께 남아야 합니다.
- [제안] 한 세션·토큰이 10분에 서로 다른 회원·주문 번호를 50건 이상 조회
- [제안] 조회 대상 ID가 로그인 ID와 다른데 200 응답
- [원문] 오류율만 보면 성공한 조회를 놓침. 정상 응답(200)의 조회량도 경보에 포함 ([OGP, Parking.sg 사고 설명 (2026.12.15)](https://opengovsg.substack.com/p/parkingsg-security-incident-how-did))
- **오탐 줄이기:** 상담·정산 배치 계정은 허용 목록으로 분리
- **ATT&CK:** T1190
- **사고 예:** 2026.12.28 [글로우데이즈 (글로우픽 프로필 API, 별건)](../Korea/2026/INC-2026-1228-GLOWPICK-API_KR.md), 2026.12.14 [Parking.sg (정부 주차 결제 앱 내부 관리 시스템, 싱가포르)](../global/2026/INC-2026-1214-PARKING-SG_KR.md), 2026.11.26 [Sh수협은행 (홈페이지 본인정보 조회 서비스)](../Korea/2026/INC-2026-1126-SUHYUP-BANK_KR.md), 2026.11.26 [고고밴코리아 (기업 물류 플랫폼 고고엑스)](../Korea/2026/INC-2026-1126-GOGOX_KR.md), 2026.10.14 [금융권 16개사](../Korea/2026/INC-2026-1014-FINANCE-16_KR.md)

### W2. 인증 없이 열린 API·테스트 페이지

- **로그:** API 게이트웨이·WAF 로그. 인증 토큰 유무를 필드로 남깁니다.
- [제안] 개인정보를 돌려주는 API가 인증 토큰 없는 요청에 200 응답
- [제안] 운영 도메인에서 test·dev·swagger·actuator 경로가 200 응답
- [제안] 몇 달간 호출이 없던 구형 API 버전이 다시 호출됨
- **오탐 줄이기:** 헬스 체크·공개 API는 경로로 제외
- **ATT&CK:** T1190
- **사고 예:** 2026.11.27 [NHN와플랫](../Korea/2026/INC-2026-1127-NHN-WAPLAT_KR.md), 2026.11.27 [굿닥](../Korea/2026/INC-2026-1127-GOODOC_KR.md), 2026.10.14 [식품의약품안전처·한국의약품안전관리원 (의약품안전나라)](../Korea/2026/INC-2026-1014-MFDS-NEDRUG_KR.md), 2026.10.14 [금융권 16개사](../Korea/2026/INC-2026-1014-FINANCE-16_KR.md), 2026.09.10 [앱튜브 (하이타이 앱)](../Korea/2026/INC-2026-0910-HITAI_KR.md)

### W3. SQL 인젝션·검색 기능으로 DB 조회

- **로그:** WAF, 웹 오류 로그, DB 감사 로그
- [제안] 검색·목록 파라미터에 UNION, SLEEP, information\_schema (이중 인코딩 포함)
- [제안] 웹 서비스 DB 계정이 information\_schema를 조회하거나 평소보다 10배 많은 행을 읽음
- [제안] 같은 URL에서 파라미터만 바뀐 요청과 DB 오류 응답이 짧은 시간에 몰림
- **오탐 줄이기:** 통계·관리자 검색은 별도 DB 계정으로 분리
- **ATT&CK:** T1190
- **사고 예:** 2026.12.26 [매트릭스클라우드 (콜센터 솔루션, 동원F&B 등 고객사)](../Korea/2026/INC-2026-1226-MATRIXCLOUD_KR.md), 2026.12.22 [나인뷰 (주식 교육 플랫폼 나주다·나주다 스쿨)](../Korea/2026/INC-2026-1222-NINEVIEW-NAJUDA_KR.md), 2026.12.21 [KT클라우드 (기업용 그룹웨어 비즈오피스)](../Korea/2026/INC-2026-1221-KTCLOUD-BIZOFFICE_KR.md), 2026.12.09 [SOOP(숲토어)](../Korea/2026/INC-2026-1209-SOOP_KR.md), 2026.12.07 [한국과학영재학교 (학사 시스템·교내 메신저)](../Korea/2026/INC-2026-1207-KSA-ACADEMIC_KR.md)

### W4. 파일 업로드 뒤 웹셸 실행

- **로그:** 웹 서버 프로세스 생성(Sysmon 1, 4688, auditd), 파일 생성(Sysmon 11), 웹 접속 로그
- [원문] w3wp.exe 바로 아래 cmd.exe, whoami.exe, hostname.exe ([Huntress, NemesIIS 분석 (2026.12.15 갱신)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [원문] 정상 사용이 없는 경로의 .jsp가 POST에 수 MB를 응답 ([PTC, Windchill 권고 (2026.8.26 갱신)](https://www.ptc.com/en/about/trust-center/advisory-center/active-advisories/windchill-flexplm-rce-vulnerability))
- [제안] php-fpm·java·tomcat 프로세스가 sh, bash, cmd를 실행
- [제안] 업로드 폴더의 스크립트 확장자(.jsp, .aspx, .php) 요청이 200 응답
- **오탐 줄이기:** 배포 도구가 만드는 파일은 배포 시간과 계정으로 제외
- **ATT&CK:** T1190, T1505.003
- **사고 예:** 2026.12.28 [한국교육학술정보원 (학술연구정보서비스 RISS)](../Korea/2026/INC-2026-1228-KERIS-RISS_KR.md), 2026.12.09 [극동대학교 (학생역량강화시스템)](../Korea/2026/INC-2026-1209-KDU-UNIV_KR.md), 2026.11.25 [한국생산성본부 (에듀테크센터 온라인 교육사이트)](../Korea/2026/INC-2026-1125-KPC-EDUTECH_KR.md), 2026.10.22 [국제예술대학교 (홈페이지)](../Korea/2026/INC-2026-1022-KUKJE-ARTS-UNIV_KR.md), 2026.10.06 [여의도순복음교회 (ERP·성도 정보)](../Korea/2026/INC-2026-1006-YOIDO-FGC_KR.md)

### W5. IIS·ASP.NET NemesIIS (CVE-2026-142748)

- **로그:** IIS 로그, HTTP.sys 오류 로그, Sysmon 1·11·23, 보안 4663
- [원문] w3wp.exe가 vbc.exe를 연달아 두 번 실행, cmd.exe 출력이 Windows\TEMP\o\_\*.txt로 저장 ([Huntress, NemesIIS 분석 (2026.12.15 갱신)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [원문] IIS 로그의 WinSxS aspnet\_webadmin 경로, 1초 안에 폴더 이름만 바뀐 요청(404 뒤 200) ([Huntress, NemesIIS 분석 (2026.12.15 갱신)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [원문] w3wp.exe 아래 findstr가 machineKey·validationKey를 검색 ([Huntress, NemesIIS 분석 (2026.12.15 갱신)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [원문] 응답 헤더 X-NemesIIS. HTTP.sys가 거부한 요청 기록도 확인 ([Infrawatch, NemesIIS·ARTEX (2026.12.11)](https://infrawatch.com/blog/artex-us-government-servers-nemesiis))
- [원문] 로더가 메모리에만 남으므로 패치 뒤 앱 풀 전체 재시작 ([SOCRadar, NemesIIS 캠페인 (2026.12.12)](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/))
- **오탐 줄이기:** 컴파일(vbc.exe)만 있으면 정상 배포일 수 있음. 약 10초 안의 파일 읽기와 함께 볼 것
- **ATT&CK:** T1190
- **사고 예:** 2026.12.16 [미국 법무부 (비상연락 시스템, 미국)](../global/2026/INC-2026-1216-US-DOJ-EMERGENCY-COMMS_KR.md), 2026.12.15 [래피즈 패리시 보안관실 (루이지애나주, 미국)](../global/2026/INC-2026-1215-RAPIDES-PARISH-SHERIFF_KR.md), 2026.12.14 [오마하시·더글러스 카운티 (네브래스카주, 미국)](../global/2026/INC-2026-1214-OMAHA-DOUGLAS-COUNTY_KR.md), 2026.12.14 [샌디에이고 지방법원 (캘리포니아주, 미국)](../global/2026/INC-2026-1214-SAN-DIEGO-SUPERIOR-COURT_KR.md), 2026.12.08 [NemesIIS(.NET·IIS 원격 코드 실행) 대량 악용 (미국 등 여러 나라)](../global/2026/INC-2026-1208-NEMESIIS-CVE-2026-142748_KR.md)

### W6. 외부에 열린 업무 서버 취약점

- **로그:** 각 제품의 접속 로그·애플리케이션 로그
- [원문] PeopleSoft: 외부 IP의 POST /PSEMHUB/hub, /PSIGW/HttpListeningConnector. 서버에서 외부로 나가는 TCP 445 ([Google GTIG, PeopleSoft (2026.6.11)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- [원문] Windchill: /Windchill/login/\*.jsp로 가는 POST, X-windchill-req 헤더 ([PTC, Windchill 권고 (2026.8.26 갱신)](https://www.ptc.com/en/about/trust-center/advisory-center/active-advisories/windchill-flexplm-rce-vulnerability))
- [원문] SharePoint: /\_trust/default.aspx로 가는 비정상 요청과 w3wp.exe의 메모리 내 .NET 어셈블리 로드 ([Kudelski Security, SharePoint (2026.7.24)](https://kudelskisecurity.com/research/widespread-exploitation-of-microsoft-sharepoint))
- [원문] TeamCity 로그의 XStream ConversionException, 이름이 scan으로 시작하는 빌드 에이전트 ([JetBrains, TeamCity 추가 안내 (2026.8.7)](https://blog.jetbrains.com/teamcity/2026/08/cve-2026-63077-update/))
- [원문] Zimbra: zimbra.log의 "Service status change" 줄에 셸 문자가 섞임 ([CERT Polska, Zimbra (2026.8.17)](https://moje.cert.pl/komunikaty/2026/145/aktywnie-wykorzystywana-podatnosc-w-zimbra-collaboration-suite/))
- [원문] N-central: POST /dms/services/ServerUI 본문의 exceptionName ([Lupovis, N-central (2026.11.12)](https://www.lupovis.io/blog/ncentral-4everable2shell-miners-on-live-servers))
- **오탐 줄이기:** 패치가 막은 시도도 로그에 남으므로 파일 생성·자식 프로세스로 성공 여부를 가릴 것
- **ATT&CK:** T1190
- **사고 예:** 2026.11.12 [N-able N-central 4EverAble2Shell (여러 나라)](../global/2026/INC-2026-1112-NABLE-NCENTRAL_KR.md), 2026.08.28 [JetBrains Cadence (체코)](../global/2026/INC-2026-0905-JETBRAINS-CADENCE_KR.md), 2026.08.17 [Zimbra 메일 서버 SNMP 취약점 CVE-2026-73570 대량 악용 (여러 나라)](../global/2026/INC-2026-0821-ZIMBRA-SNMP_KR.md), 2026.08.06 [스위스 연방 정보통신청 BIT (SharePoint 서버, 스위스)](../global/2026/INC-2026-0806-SWISS-BIT-SHAREPOINT_KR.md), 2026.07.22 [PTC Windchill·FlexPLM 사용 기업 (Cl0p 추정, 여러 나라)](../global/2026/INC-2026-0722-CLOP-PTC-WINDCHILL_KR.md), 2026.06.10 [Oracle PeopleSoft 제로데이(CVE-2026-35273) 대량 악용 (미국 등)](../global/2026/INC-2026-0610-ORACLE-PEOPLESOFT_KR.md)

### W7. VPN·방화벽·가상화 관리 장비

- **로그:** 장비 이벤트·감사 로그. 장비 안에서 지워질 수 있어 외부 syslog 사본을 봅니다.
- [원문] Ivanti EPMM: /mifs/c/(app|aft)store/fob와 =gPath가 함께 있는 요청 ([Unit 42, Ivanti EPMM (2026.2.17)](https://unit42.paloaltonetworks.com/ivanti-cve-2026-1281-cve-2026-1340/))
- [원문] Ivanti Connect Secure: URL 경로와 X-DSCGI-PATH 헤더 값이 다름 ([Volexity, Ivanti ICS (2026.10.13)](https://www.volexity.com/blog/2026/10/13/a-series-of-unauthenticated-events-chained-exploitation-of-ivanti-connect-secure-zero-days/))
- [원문] Cisco SD-WAN: auth.log의 모르는 IP "Accepted publickey for vmanage-admin" ([Cisco, SD-WAN 권고 (2026.5.14)](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-sdwan-rpa2-v69WY2SW.html))
- [원문] vCenter: PUT /rest/appliance/access/ssh 뒤 로컬 관리자 계정 생성과 SSH 로그인 ([Google GTIG, ARMORY CASTLE vSphere (2026.11.19)](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere))
- [원문] RecoverPoint: PUT /manager/text/deploy ([Google GTIG, RecoverPoint (2026.2.17)](https://cloud.google.com/blog/topics/threat-intelligence/unc6201-exploiting-dell-recoverpoint-zero-day))
- [원문] BeyondTrust: bomgar-scc에서 시작된 cmd·powershell·curl ([Unit 42, BeyondTrust (2026.2.19)](https://unit42.paloaltonetworks.com/beyondtrust-cve-2026-1731/))
- **오탐 줄이기:** 자산 목록의 관리 IP와 작업 신청 시간을 대조
- **ATT&CK:** T1190
- **사고 예:** 2026.12.16 [Cisco Secure Firewall ASA·FTD 제로데이 CVE-2026-131524 (여러 나라)](../global/2026/INC-2026-1215-CISCO-ASA-FTD-ZERODAY_KR.md), 2026.10.15 [BeyondTrust → vCenter 제로데이 체인 Armory Castle (여러 나라)](../global/2026/INC-2026-1015-ARMORY-CASTLE-VCENTER_KR.md), 2026.10.13 [Ivanti Connect Secure 제로데이 (여러 나라)](../global/2026/INC-2026-1013-IVANTI-ICS-ZERODAY_KR.md), 2026.05.14 [시스코 카탈리스트 SD-WAN 취약점 대량 악용 (여러 나라)](../global/2026/INC-2026-0514-CISCO-SDWAN_KR.md), 2026.02.17 [Dell RecoverPoint for VMs 제로데이 악용 UNC6201 (여러 나라)](../global/2026/INC-2026-0217-DELL-RECOVERPOINT_KR.md), 2026.02.12 [BeyondTrust 원격지원 RCE 대량 악용 CVE-2026-1731 (여러 나라)](../global/2026/INC-2026-0212-BEYONDTRUST_KR.md), 2026.01.29 [Ivanti EPMM 제로데이 CVE-2026-1281·1340 (여러 나라)](../global/2026/INC-2026-0129-IVANTI-EPMM_KR.md)

### W8. AI 에이전트 자동 공격 (ARTEX 등)

- **로그:** 웹 접속 로그, 계정 생성 로그, 서버의 외부 통신 로그
- [원문] User-Agent에 artex가 든 요청 ([FBI IC3, ARTEX PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- [원문] 몇 초 간격으로 만들어진 계정, 번호가 이어지는 계정 이름 ([FBI IC3, ARTEX PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- [원문] 서버에서 LLM API로 나가는 호출을 다른 의심 활동과 함께 확인 ([FBI FLASH-20261113-001 (2026.11.13)](https://www.ic3.gov/csa/2026/261113.pdf))
- [원문] 가정용 프록시를 쓰므로 속도 제한은 IP보다 세션 기준 ([Hunt.io, 항공우주 표적 AI 에이전트 (2026.12.21)](https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers))
- [제안] 한 세션이 1시간 안에 인젝션, 경로 조작, 업로드 등 서로 다른 공격 유형을 시도
- **오탐 줄이기:** 자체 모의해킹 일정·계정과 대조. User-Agent는 쉽게 바뀜
- **ATT&CK:** T1190, T1595
- **사고 예:** 2026.12.23 [ARTEX AI 에이전트의 미국 정부·방산 협력사 침투 (미국)](../global/2026/INC-2026-1223-ARTEX-US-GOV-DEFENSE_KR.md), 2026.12.14 [Parking.sg (정부 주차 결제 앱 내부 관리 시스템, 싱가포르)](../global/2026/INC-2026-1214-PARKING-SG_KR.md), 2026.11.13 [ARTEX AI 침투 캠페인 (여러 나라)](../global/2026/INC-2026-1113-ARTEX-FBI_KR.md), 2026.10.19 [Cairn AI 에이전트 웹 공격 (미국·캐나다·호주·일본)](../global/2026/INC-2026-1019-CAIRN-AI-AGENT_KR.md), 2026.10.14 [금융권 16개사](../Korea/2026/INC-2026-1014-FINANCE-16_KR.md)

## 계정·키 사용

### A1. 크리덴셜 스터핑·무작위 대입

- **로그:** 인증 로그(성공·실패 모두), 인증번호 검증 로그
- [제안] IP나 ASN 하나에서 10분에 서로 다른 ID 20개 이상 실패하고 그중 성공이 섞임
- [제안] 전체 로그인 실패율이 같은 요일·시간 평균의 3배 이상
- [제안] 한 계정의 인증번호 검증 실패가 10회 이상
- **오탐 줄이기:** 회사·학교 공용 IP는 ID당 실패 횟수로 판단
- **ATT&CK:** T1110
- **사고 예:** 2026.12.22 [왓챠 (OTT, 개별구매 선물하기·TV 로그인)](../Korea/2026/INC-2026-1222-WATCHA-GIFT_KR.md), 2026.12.22 [와드 (식당 예약 캐치테이블)](../Korea/2026/INC-2026-1222-CATCHTABLE_KR.md), 2026.11.12 [NHN두레이](../Korea/2026/INC-2026-1112-NHN-DOORAY_KR.md), 2026.10.19 [스퀘어 에닉스 (일본)](../global/2026/INC-2026-1019-SQUARE-ENIX_KR.md), 2026.06.30 [마크로밀엠브레인 (패널파워)](../Korea/2026/INC-2026-0630-PANELPOWER_KR.md), 2026.03.12 [삼성물산 (SSF샵)](../Korea/2026/INC-2026-0312-SSF-SHOP_KR.md)

### A2. 관리자·직원 계정 도용

- **로그:** 관리자 페이지 로그인·조회·다운로드 로그
- [제안] 처음 보는 국가·ASN·기기에서 관리자 로그인 뒤 1시간 안에 회원 목록 내려받기
- [제안] 퇴사·휴면·초기 비밀번호 계정의 로그인
- [제안] 한 관리자의 하루 조회 건수가 최근 30일 최대치를 넘음
- **오탐 줄이기:** 출장·신규 기기는 추가 인증 결과와 함께 판단
- **ATT&CK:** T1078
- **사고 예:** 2026.12.22 [와드 (식당 예약 캐치테이블)](../Korea/2026/INC-2026-1222-CATCHTABLE_KR.md), 2026.12.19 [바바그라운드 (여행 플랫폼 노는법)](../Korea/2026/INC-2026-1219-NONEUNBEOP_KR.md), 2026.12.09 [서울시 통합건강증진사업지원단 (홈페이지)](../Korea/2026/INC-2026-1209-SEOUL-HEALTH-SUPPORT_KR.md), 2026.12.07 [한국과학영재학교 (학사 시스템·교내 메신저)](../Korea/2026/INC-2026-1207-KSA-ACADEMIC_KR.md), 2026.08.25 [메크로스 (통합관리자 시스템)](../Korea/2026/INC-2026-0825-MECROSS_KR.md), 2026.07.11 [뉴지스탁](../Korea/2026/INC-2026-0711-NEWSYSTOCK_KR.md)

### A3. 클라우드 접근 키 도용

- **로그:** CloudTrail 등 클라우드 감사 로그. S3 객체 읽기는 데이터 이벤트를 따로 켜야 남습니다.
- [원문] GetCallerIdentity 호출 뒤 그 자격증명이 우리 인프라 밖에서 쓰임 ([StepSecurity, LiteLLM 1.107.0 (2026.10.21)](https://www.stepsecurity.io/blog/litellm-1-107-0-compromised-pypi-backdoored-wheels-credential-stealer))
- [원문] CreateAccessKey, UpdateAssumeRolePolicy 호출과 신뢰 정책의 "AWS": "\*" ([StepSecurity, WFX Phantom (2026.11.12)](https://www.stepsecurity.io/blog/wfx-phantom-the-github-actions-secret-stealer))
- [제안] 90일 이상 안 쓰던 키의 호출, 키 하나의 GetObject 건수 급증
- **오탐 줄이기:** 배포·백업 역할은 출발지 IP를 고정해 예외 처리
- **ATT&CK:** T1078.004
- **사고 예:** 2026.12.29 [네오위즈 (게임 포털 피망)](../Korea/2026/INC-2026-1229-NEOWIZ-PMANG_KR.md), 2026.12.25 [네이버클라우드 (공공기관용 쿠버네티스 서비스 NKS)](../Korea/2026/INC-2026-1225-NAVER-CLOUD-GOV-NKS_KR.md), 2026.12.18 [모비릭스](../Korea/2026/INC-2026-1218-MOBIRIX_KR.md), 2026.12.16 [겟스마트 (기업 교육 플랫폼 관리자 사이트)](../Korea/2026/INC-2026-1216-GETSMART_KR.md), 2026.12.03 [솔트웨어 (핏클라우드)](../Korea/2026/INC-2026-1203-SALTWARE_KR.md)

### A4. API 인증키·세션 토큰 재사용

- **로그:** API 게이트웨이의 키별 호출 로그, 세션 로그
- [제안] 발급 때 등록한 IP 밖에서 API 인증키 호출
- [제안] 한 세션 토큰이 서로 다른 IP·User-Agent에서 동시에 사용됨
- [제안] 공개 저장소에서 자사 도메인과 키 형식을 매일 검색
- **오탐 줄이기:** 이동통신망은 IP가 자주 바뀌므로 User-Agent와 함께 판단
- **ATT&CK:** T1078, T1550
- **사고 예:** 2026.12.27 [토스페이먼츠 (페이나우비즈 내부 테스트 상점)](../Korea/2026/INC-2026-1227-TOSS-PAYMENTS-PAYNOWBIZ_KR.md), 2026.12.18 [다우기술 (쇼핑몰 통합관리 사방넷)](../Korea/2026/INC-2026-1218-DAOU-SABANGNET_KR.md), 2026.12.12 [웅진씽크빅 (스마트올)](../Korea/2026/INC-2026-1212-WOONGJIN-THINKBIG_KR.md), 2026.11.14 [대학 28\~30곳 (rERP)](../Korea/2026/INC-2026-1114-UNIV-RERP_KR.md), 2026.07.28 [멜로밍](../Korea/2026/INC-2026-0728-MELLOMING_KR.md)

### A5. 보이스피싱으로 SSO·MFA 탈취

- **로그:** IdP(Okta, Entra) 로그, 메일·SaaS 감사 로그
- [원문] 익명화 IP에서 MFA 재설정·정책 변경·관리자 앱 접근이 허용됨 ([Mandiant, ShinyHunters SaaS 탈취 (2026.1.31)](https://cloud.google.com/blog/ja/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft?hl=ja))
- [원문] MFA 등록 알림 메일이 바로 삭제됨 ([Mandiant, ShinyHunters SaaS 탈취 (2026.1.31)](https://cloud.google.com/blog/ja/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft?hl=ja))
- [원문] SharePoint에서 한 세션이 5분 안에 문서 50개 이상 접근, User-Agent에 PowerShell ([Mandiant, ShinyHunters SaaS 탈취 (2026.1.31)](https://cloud.google.com/blog/ja/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft?hl=ja))
- [제안] 헬프데스크가 처리한 MFA 재등록 뒤 24시간 안에 새 기기에서 로그인
- **오탐 줄이기:** 기기 교체 신청 기록과 대조
- **ATT&CK:** T1566.004, T1078
- **사고 예:** 2026.08.28 [맥케슨 (의약품 유통·헬스케어 IT, 미국)](../global/2026/INC-2026-0828-MCKESSON_KR.md), 2026.08.06 [UNC6671 헬프데스크 보이스피싱 캠페인 (Point72 등 월가 헤지펀드, 미국)](../global/2026/INC-2026-0806-HEDGEFUND-VISHING_KR.md), 2026.03.18 [Aura (미국)](../global/2026/INC-2026-0318-AURA_KR.md), 2026.01.22 [보이스피싱 연동 SSO 피싱 키트 캠페인 (여러 나라)](../global/2026/INC-2026-0122-VISHING-SSO-KIT_KR.md)

### A6. VPN·원격접속 계정 도용

- **로그:** VPN 인증 로그, 방화벽 설정 변경 로그, 도메인 컨트롤러 보안 로그
- [원문] 예상 밖 지역의 VPN 접속, VPN 주소 대역에서 시작된 내부 이동 ([AWS, FortiGate AI 공격 (2026.2.20)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- [원문] 4662 이벤트 중 복제 관련 GUID(DCSync) ([AWS, FortiGate AI 공격 (2026.2.20)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- [원문] 로깅을 끈 방화벽 규칙 추가, 저장된 계정이 든 RDP 북마크 사용 ([CERT Polska, 에너지 사고 보고서 (2026.1.30)](https://cert.pl/en/uploads/docs/CERT_Polska_Energy_Sector_Incident_Report_2025.pdf))
- [원문] 방화벽·VPN 사용자를 전수 점검하고 모르는 REST API 키 확인 ([FBI·USSS, FortiBleed 공동 권고 (2026.10.6)](https://www.ic3.gov/CSA/2026/261006.pdf))
- [제안] MFA를 안 거친 VPN 로그인 성공
- **오탐 줄이기:** 재택·해외 근무자 목록과 대조
- **ATT&CK:** T1078, T1133
- **사고 예:** 2026.11.18 [오사키전기공업 (스마트미터 제조, 일본)](../global/2026/INC-2026-1118-OSAKI-ELECTRIC_KR.md), 2026.10.15 [더존비즈온](../Korea/2026/INC-2026-1015-DOUZONE_KR.md), 2026.06.13 [FortiBleed FortiGate 계정 탈취 (194개국)](../global/2026/INC-2026-0613-FORTIBLEED_KR.md), 2026.02.20 [FortiGate 600여 대 AI 활용 대량 침투 (55개국)](../global/2026/INC-2026-0220-FORTIGATE-AI_KR.md), 2026.01.24 [폴란드 재생에너지 발전소·열병합발전소 (폴란드)](../global/2026/INC-2026-0124-POLAND-ENERGY_KR.md)

## 협력사·클라우드 경유

### C1. 유지보수·원격관리 경로로 들어온 랜섬웨어

- **로그:** 원격접속 로그, 프로그램 설치 기록, RMM 명령 이력
- [원문] RDP 접속 뒤 AnyDesk·Chrome 원격 데스크톱 설치, 7-Zip 압축, MEGASync 반출 ([Huntress, NightSpire (2026.4.7)](https://www.huntress.com/blog/nightspire-ransomware))
- [원문] ScreenConnect의 Run Command 이력과 확장 설치 기록. 경보가 없어도 확인 ([BleepingComputer, ScreenConnect MSP 공격 (2026.11.11)](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations))
- [제안] 유지보수 계정이 작업 신청 시간 밖에 접속하거나 신청하지 않은 서버에 접속
- **오탐 줄이기:** 승인한 원격 도구와 설치 해시를 목록으로 관리
- **ATT&CK:** T1199, T1219
- **사고 예:** 2026.12.08 [의료기관 136곳](../Korea/2026/INC-2026-1208-HOSPITALS-136_KR.md), 2026.11.11 [ConnectWise ScreenConnect 경유 MSP (여러 나라)](../global/2026/INC-2026-1111-SCREENCONNECT-MSP_KR.md), 2026.09.11 [디지털청 정부 솔루션 서비스(GSS) (일본)](../global/2026/INC-2026-0911-JP-DIGITAL-AGENCY_KR.md), 2026.02.13 [일본의과대학 무사시코스기병원 (일본)](../global/2026/INC-2026-0213-NMS-MUSASHIKOSUGI_KR.md)

### C2. SaaS 연동 앱·OAuth 토큰 악용

- **로그:** Entra 서비스 주체 로그인·감사 로그, SaaS 접근 로그, 데이터 웨어하우스 쿼리 로그
- [원문] 서비스 주체가 업체의 평소 주소 밖에서 로그인 ([Huntress, ConnectWise 백업 앱 (2026.10.19 갱신)](https://www.huntress.com/blog/vendor-credential-enables-unauthorized-access))
- [원문] Add service principal credentials, Add member to role, Update application 기록 ([Huntress, ConnectWise 백업 앱 (2026.10.19 갱신)](https://www.huntress.com/blog/vendor-credential-enables-unauthorized-access))
- [제안] 연동 앱 하나의 조회·내보내기량이 평소의 5배 이상
- [제안] 90일간 안 쓴 연동 앱의 재사용
- **오탐 줄이기:** 업체가 출발지 IP를 공지하면 허용 목록으로 등록
- **ATT&CK:** T1199, T1528
- **사고 예:** 2026.12.12 [에어프레미아 (믹스패널)](../Korea/2026/INC-2026-1212-AIR-PREMIA-MIXPANEL_KR.md), 2026.10.17 [ConnectWise Cloud Backup → M365 테넌트 (여러 나라)](../global/2026/INC-2026-1017-CONNECTWISE-CLOUD-BACKUP_KR.md), 2026.06.17 [Klue 경유 Salesforce 데이터 탈취 (LastPass·BeyondTrust 등, 캐나다·미국)](../global/2026/INC-2026-0617-KLUE-SALESFORCE_KR.md), 2026.04.19 [Vercel (미국)](../global/2026/INC-2026-0419-VERCEL_KR.md), 2026.04.11 [Rockstar Games (미국)](../global/2026/INC-2026-0411-ROCKSTAR-GAMES_KR.md), 2026.04.07 [Anodot 연동 고객사 (여러 나라)](../global/2026/INC-2026-0407-ANODOT-SAAS_KR.md)

### C3. 외부 스크립트·CDN 변조 (결제·로그인 페이지)

- **로그:** CSP 위반 보고, 외부 스크립트 해시 기록, 브라우저 통신 기록
- [원문] 결제 페이지에서 WebRTC 연결 발생 ([Report URI, UserWay (2026.12.17)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/))
- [원문] 파일 이름이 아니라 내용으로 확인. 정상 jQuery는 약 90KB인데 로더는 약 12KB ([Guardio Labs, PartyLine (2026.12.24)](https://guard.io/labs/partyline---the-card-skimming-crew-behind-papercut-on-300-payment-pages))
- [제안] 결제·로그인 페이지 외부 스크립트의 해시를 매시간 비교
- [제안] CSP connect-src 위반 보고에 처음 보는 호스트
- **오탐 줄이기:** 업체 정기 배포는 배포 공지와 대조
- **ATT&CK:** T1195.002, T1059.007
- **사고 예:** 2026.12.24 [PartyLine 결제 페이지 카드 스키밍 (8개국)](../global/2026/INC-2026-1224-PARTYLINE-SKIMMER_KR.md), 2026.12.17 [UserWay (웹 접근성 위젯, 미국)](../global/2026/INC-2026-1217-USERWAY-WIDGET_KR.md), 2026.11.24 [토큰포스트 (가상자산 전문매체 홈페이지)](../Korea/2026/INC-2026-1124-TOKENPOST_KR.md), 2026.10.29 [Polymarket (예측시장, 외부 스크립트 DebugBear 경유, 미국)](../global/2026/INC-2026-1029-POLYMARKET-DEBUGBEAR_KR.md), 2026.10.23 [심폴 (식물 전문 쇼핑몰)](../Korea/2026/INC-2026-1023-SIMPOL_KR.md), 2026.10.23 [굿스마일컴퍼니 (일본)](../global/2026/INC-2026-1023-GOOD-SMILE_KR.md)

### C4. 개발 공급망 (패키지·CI·AI 코딩 도구)

- **로그:** CI 실행 로그, 패키지 잠금 파일, 개발 PC EDR, GitHub 감사 로그
- [원문] npm, node, bun으로 이어지는 프로세스와 node·bun의 169.254.169.254 접속 ([Microsoft, Red Hat npm Miasma (2026.6.2)](https://microsoft.com/en-us/security/blog/2026/06/02/preinstall-persistence-inside-red-hat-npm-miasma-credential-stealing-campaign))
- [원문] 저장소에 갑자기 생긴 .claude, .cursor, .vscode/tasks.json, .github/setup.js ([StepSecurity, Miasma GitHub (2026.6.5)](https://www.stepsecurity.io/blog/miasma-worm-hits-microsoft-again-azure-functions-action-and-72-other-repositories-disabled-after-supply-chain-attack-targeting-ai-coding-agents))
- [원문] Actions 실행 번호가 비어 있으면 실행 뒤 삭제된 흔적 ([StepSecurity, WFX Phantom (2026.11.12)](https://www.stepsecurity.io/blog/wfx-phantom-the-github-actions-secret-stealer))
- [원문] 토큰 폐기 전에 gh-token-monitor 서비스부터 제거. 폐기를 감지하면 홈 폴더를 지움 ([Snyk, TanStack (2026.5.11)](https://snyk.io/blog/tanstack-npm-packages-compromised))
- [제안] IOC 파일의 패키지 버전을 잠금 파일·빌드 이미지와 대조
- **오탐 줄이기:** AI 코딩 도구 설정을 팀에서 쓰면 승인한 커밋으로 제외
- **ATT&CK:** T1195.001, T1195.002
- **사고 예:** 2026.11.12 [wfx-loot GitHub 저장소 인증 정보 탈취 (여러 나라)](../global/2026/INC-2026-1112-WFX-LOOT-GITHUB_KR.md), 2026.10.21 [LiteLLM 공급망 PyPI·Docker (여러 나라)](../global/2026/INC-2026-1021-LITELLM-SUPPLY-CHAIN_KR.md), 2026.06.05 [마이크로소프트 GitHub 저장소 73곳 (Miasma 웜, 미국)](../global/2026/INC-2026-0605-MICROSOFT-GITHUB-MIASMA_KR.md), 2026.06.01 [레드햇 npm 패키지 (@redhat-cloud-services, Miasma 웜, 미국)](../global/2026/INC-2026-0601-REDHAT-NPM-MIASMA_KR.md), 2026.05.11 [TanStack·Nx Console 공급망 연쇄 공격 (TeamPCP, 여러 나라)](../global/2026/INC-2026-0511-TANSTACK-SUPPLY-CHAIN_KR.md), 2026.03.19 [TeamPCP Trivy·GitHub Actions 공급망 공격 (여러 나라)](../global/2026/INC-2026-0319-TEAMPCP-TRIVY_KR.md)

### C5. 위탁사 시스템 침해 (우리 로그에 안 남는 경우)

- **로그:** 위탁사 연동 계정·API 호출 로그, 위탁사가 제공하는 접속 기록
- [제안] 위탁사 연동 계정의 호출 시간·건수·출발지 IP가 기준선을 벗어남
- [제안] 위탁 데이터에 표식용 가짜 고객(카나리)을 넣고 그 연락처로 오는 연락 감시
- [제안] 계약 종료 업체 계정·키의 호출, 종료 뒤 파기 확인서 미수령
- **오탐 줄이기:** 표식 고객은 실제 발송 대상에서 제외하도록 위탁사와 합의
- **ATT&CK:** T1199
- **사고 예:** 2026.12.27 [투썸플레이스 (LG CNS 인사시스템 지원서비스 G-CSS 경유)](../Korea/2026/INC-2026-1227-LGCNS-GCSS-TWOSOME_KR.md), 2026.12.22 [티피카 (커피 생두 거래 플랫폼, 옛 위탁사 애자일웨어 경유)](../Korea/2026/INC-2026-1222-TYPICA-AGILEWARE_KR.md), 2026.12.07 [행복ICT (세종로컬푸드 위탁)](../Korea/2026/INC-2026-1207-HAENGBOK-ICT_KR.md), 2026.11.26 [사이버스텝 (토레바, 일본)](../global/2026/INC-2026-1126-CYBERSTEP-TOREBA_KR.md), 2026.10.18 [하이브](../Korea/2026/INC-2026-1018-HYBE_KR.md)

## 침투 뒤 공통 (경로 미공개 사고에도 적용)

### P1. DB 대량 조회·덤프·외부 반출

- **로그:** DB 감사 로그, 서버 프로세스 로그, 방화벽 외부 전송량
- [제안] 웹 서비스 계정의 하루 조회 행 수가 최근 30일 최대치를 넘음
- [제안] DB·웹 서버에서 mysqldump, bcp, expdp, 7z 실행
- [제안] 서버에서 외부 오브젝트 스토리지·파일 공유로 1GB 이상 전송
- [원문] 공유 네트워크 폴더에 호스트 이름별로 자료를 모으는 스크립트 ([AWS, Interlock·Cisco FMC (2026.3.18)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))
- **오탐 줄이기:** 야간 백업은 계정·목적지·시간을 고정해 제외
- **ATT&CK:** T1005, T1567
- **사고 예:** 2026.12.09 [서울시 통합건강증진사업지원단 (홈페이지)](../Korea/2026/INC-2026-1209-SEOUL-HEALTH-SUPPORT_KR.md), 2026.10.06 [여의도순복음교회 (ERP·성도 정보)](../Korea/2026/INC-2026-1006-YOIDO-FGC_KR.md), 2026.09.24 [맑은소프트 (교육 LMS)](../Korea/2026/INC-2026-0924-MALGNSOFT-LMS_KR.md), 2026.03.18 [Cisco Secure FMC 제로데이 CVE-2026-20131 악용 Interlock 랜섬웨어 (여러 나라)](../global/2026/INC-2026-0318-CISCO-FMC-INTERLOCK_KR.md)

### P2. 랜섬웨어 전조

- **로그:** Sysmon, 서비스 생성(7045·4697), 예약 작업, 레지스트리
- [원문] fDenyTSConnections를 0으로 변경, 3389 허용 규칙 추가, vssadmin delete shadows ([Trend Micro, Crypto24 (2025.8.14)](https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/crypto24-ransomware-stealth-attacks))
- [원문] DC의 RDP 로그인, PsExec, LSASS 덤프, ntds.dit 복사본 생성 ([CERT Polska, 에너지 사고 보고서 (2026.1.30)](https://cert.pl/en/uploads/docs/CERT_Polska_Energy_Sector_Incident_Report_2025.pdf))
- [원문] MSBuild.exe가 C:\ProgramData\DeviceHealth\_\*의 project.xml 실행 ([Huntress, NemesIIS 분석 (2026.12.15 갱신)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [제안] 백업 서버 관리 콘솔 로그인과 백업 작업 삭제
- **오탐 줄이기:** IT 자동화 도구는 서명과 실행 계정으로 제외
- **ATT&CK:** T1486, T1490
- **사고 예:** 2026.12.08 [의료기관 136곳](../Korea/2026/INC-2026-1208-HOSPITALS-136_KR.md), 2026.12.06 [LG에너지솔루션](../Korea/2026/INC-2026-1206-LG-ENERGY-SOLUTION_KR.md), 2026.04.08 [액션파워 (다글로)](../Korea/2026/INC-2026-0408-DAGLO_KR.md), 2026.01.27 [전남대학교병원](../Korea/2026/INC-2026-0127-CNUH_KR.md), 2026.01.24 [폴란드 재생에너지 발전소·열병합발전소 (폴란드)](../global/2026/INC-2026-0124-POLAND-ENERGY_KR.md)

### P3. 오래 숨은 백도어와 로그 삭제

- **로그:** syslog 수신량, cron·systemd 변경, SSH 키 파일
- [원문] syslog 전송이 한 세션 동안만 끊기면 로그 조작의 강한 신호 ([Google GTIG, ARMORY CASTLE BeyondTrust (2026.10.15)](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-beyondtrust))
- [원문] 0~2바이트로 비워진 로그, authorized\_keys의 낯선 키 ([Cisco Talos, UAT-8616 (2026.2.25)](https://blog.talosintelligence.com/uat-8616-sd-wan/))
- [제안] 장비·서버별 로그 수신량이 0이 되면 1시간 안에 경보
- [제안] 웹 루트·cron·systemd의 새 파일을 매일 배포 이력과 대조
- **오탐 줄이기:** 정기 재시작·로그 교체 시간은 제외
- **ATT&CK:** T1070, T1098.004
- **사고 예:** 2026.12.04 [절세로봇 (세무관리 서비스 운영 서버)](../Korea/2026/INC-2026-1204-JEOLSE-ROBOT_KR.md), 2026.10.15 [BeyondTrust → vCenter 제로데이 체인 Armory Castle (여러 나라)](../global/2026/INC-2026-1015-ARMORY-CASTLE-VCENTER_KR.md), 2026.07.11 [뉴지스탁](../Korea/2026/INC-2026-0711-NEWSYSTOCK_KR.md), 2026.06.15 [중국 연계 UNC6508의 REDCap 연구 서버 침해 (미국·캐나다)](../global/2026/INC-2026-0615-UNC6508-REDCAP_KR.md), 2026.05.14 [시스코 카탈리스트 SD-WAN 취약점 대량 악용 (여러 나라)](../global/2026/INC-2026-0514-CISCO-SDWAN_KR.md)

## 게임사 추가 항목

### G1. 런처·패처·업데이트 채널 변조

- **로그:** CDN 원본 객체 변경 로그, 런처 텔레메트리, 이용자 PC 점검 도구
- [제안] CDN 원본의 JS·패치 파일이 배포 시간 밖에 바뀌거나 릴리스 매니페스트 해시와 다름
- [원문] 니케 런처 debug.log의 k2f\_chan 문자열 ([BleepingComputer, 니케 런처 (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- [원문] 런처 로그 폴더에서 LuaJIT 바이트코드(1B 4C 4A 01)로 시작하는 약 50KB 넘는 .log 파일 ([Bitdefender Labs, 니케 런처 (2026.11.12)](https://www.bitdefender.com/en-us/blog/labs/nikke-game-launcher-malware))
- [원문] 브라우저가 아닌 프로세스가 Login Data, Local State를 여는 행위 ([Bitdefender Labs, 니케 런처 (2026.11.12)](https://www.bitdefender.com/en-us/blog/labs/nikke-game-launcher-malware))
- [원문] 업데이트로 깔린 악성코드가 DaouSupport 계정과 원격 데스크톱을 30분마다 다시 만듦 ([다우오피스 안내 (2026.11.17)](https://daouoffice.com/edm/messenger-security.html))
- [제안] 서비스가 참조하는 외부 도메인의 만료일·소유자 변경
- **오탐 줄이기:** 런처 안의 내장 브라우저·Lua 실행은 정상 동작이므로 접속 도메인과 파일 해시로 구분
- **ATT&CK:** T1195.002
- **사고 예:** 2026.12.14 [DEUTZ (SerDia 엔진 진단 SW 업데이트, 독일)](../global/2026/INC-2026-1214-DEUTZ-SERDIA_KR.md), 2026.11.17 [다우기술 (다우오피스)](../Korea/2026/INC-2026-1117-DAOU-OFFICE_KR.md), 2026.11.03 [승리의 여신: 니케 PC 런처](../Korea/2026/INC-2026-1103-NIKKE-LAUNCHER_KR.md), 2026.05.05 [데몬 툴즈 설치 파일 변조 (AVB Disc Soft, 여러 나라)](../global/2026/INC-2026-0505-DAEMON-TOOLS_KR.md)

### G2. 운영툴·게임 서버 관리 기능 악용

- **로그:** GM툴·지급 로그, 게임 서버 관리 API 로그, 게이트웨이의 원본 IP
- [제안] 운영툴 요청의 X-Forwarded-For와 실제 연결 IP가 다름
- [제안] 운영툴에서 재화 지급·계정 조회가 근무 시간 밖이나 승인 번호 없이 실행됨
- [제안] 클라이언트에 노출되면 안 되는 서버 함수가 이용자 세션에서 호출됨
- [제안] 외부 게임 서버 서비스(BaaS) 관리 콘솔의 새 IP 로그인과 데이터 내보내기
- **오탐 줄이기:** 점검·보상 지급 일정과 대조
- **ATT&CK:** T1190, T1078
- **사고 예:** 2026.12.18 [웹젠 (뮤 모나크 운영관리 서버, 외부 수탁업체)](../Korea/2026/INC-2026-1218-WEBZEN-MU-MONARCH_KR.md), 2026.12.17 [님블바이츠 (슈퍼비)](../Korea/2026/INC-2026-1217-NIMBLEBITES-SUPERB_KR.md), 2026.11.26 [뒤끝 (게임 서버 BaaS)](../Korea/2026/INC-2026-1126-THEBACKEND_KR.md), 2026.11.12 [뉴젬스튜디오 (TBH: 태스크바 히어로)](../Korea/2026/INC-2026-1112-NEWGEMS-TBH_KR.md), 2026.11.07 [시그널토크 (Maru-Jan, 일본)](../global/2026/INC-2026-1107-SIGNALTALK_KR.md)
