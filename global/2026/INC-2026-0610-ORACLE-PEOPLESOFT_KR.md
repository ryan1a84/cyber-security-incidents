# [사고 기록] Oracle PeopleSoft 제로데이(CVE-2026-35273) 대량 악용 (미국 등)

> 한 줄 요약: 100곳 넘는 조직 통보, 68%가 대학. ShinyHunters가 무인증 RCE 제로데이 악용.

| 항목 | 내용 |
|---|---|
| 사고 ID | INC-2026-0610-ORACLE-PEOPLESOFT |
| 대상 | Oracle PeopleSoft 제로데이(CVE-2026-35273) 대량 악용 (미국 등) |
| 구분 | 해외 |
| 발생일 | 5.27 |
| 공개일 | 6.10 |
| 유형 | 정보 유출 |
| 피해 | 100곳 넘는 조직 통보, 68%가 대학 |
| 원인 | PeopleSoft EMHub 무인증 RCE 제로데이 악용 |
| 피해 규모 | 큼 |
| 공격 비용 | 높음 |
| 최초 침투 경로 (공격자 관점) | 웹·API 직접 공략 |
| 무너진 통제 (실무 관점) | 패치 |
| ATT&CK 초기 침투 | T1190 Exploit Public-Facing Application (추정 매핑) |
| 근거 | [국외(공식·보도)] |
| 기록 기준일 | 2026-12-16 |

## 1. 사건 개요

- ShinyHunters가 Oracle PeopleSoft의 무인증 원격 코드 실행 제로데이로 대학 중심 100여 곳을 노렸습니다 [공식].
- Oracle은 6월 10일 정기 패치 밖 보안 경보를 냈습니다. 영국 노팅엄대학교 등이 피해 기관으로 보도됐습니다 [보도].
- 학사·인사 ERP 관리 기능이 인터넷에 열려 있던 것이 공통 원인입니다. 국내 대학 학사 시스템 사고와 바로 비교됩니다 [추정].

## 2. 공격 기법

- Oracle은 6월 10일 PeopleTools 8.61·8.62의 무인증 원격 코드 실행 취약점 CVE-2026-35273 보안 경보를 냈습니다. [공식] ([Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6)](https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/))
- GTIG·Mandiant는 ShinyHunters(UNC6240)가 경보 전인 5월 27일~6월 9일 Environment Management Hub(PSEMHUB)를 노렸다며 제로데이로 판단했습니다. [공식] ([Google Cloud 위협 인텔리전스(GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- 공격 대상은 /PSEMHUB/* 와 /PSIGW/HttpListeningConnector 엔드포인트였고, PSEMHUB.war 안에 JSP 웹셸을 심었습니다. [공식] ([Google Cloud 위협 인텔리전스(GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- 외부 SMB(445) 연결을 유도해 서버 머신 계정의 NetNTLM 해시를 가로챘을 가능성이 있습니다. [공식] ([Google Cloud 위협 인텔리전스(GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- Azure 서비스로 위장한 MeshCentral 에이전트로 원격 제어를 유지하고, SSH 자격증명 대입으로 내부에 퍼진 뒤 zstd로 압축해 SSH로 빼냈습니다. [공식] ([Google Cloud 위협 인텔리전스(GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- GTIG는 취약 엔드포인트와 연관된 100곳 넘는 조직에 통보했고, 미국이 가장 많으며 68%가 고등교육 기관입니다. [공식] ([Google Cloud 위협 인텔리전스(GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- ShinyHunters는 옛 취약점과 제로데이를 엮은 가젯 체인을 썼고 100곳 넘는 조직의 데이터를 훔쳤다고 주장했습니다. [주장] ([Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6)](https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/))

## 3. 재발 방지 점검 포인트

- **PeopleSoft EMHub:** 쓰지 않는 PSEMHUB를 내리고, 못 내리면 /PSEMHUB/*·/PSIGW/HttpListeningConnector 외부 접근을 경계에서 막습니다.
- **로그 점검:** 외부발 /PSEMHUB/hub POST, 내부 IP가 담긴 요청(SSRF), PeopleSoft 서버발 외부 445 연결을 찾습니다.
- **서버 자격증명:** 설정 파일(psappsrv.cfg 등)에 든 계정과 SSH 키를 사고 확인 즉시 교체합니다.

## 참고 자료

- Help Net Security, Oracle PeopleSoft servers under attack, Oracle pushes out-of-band security alert (2026.6.11): https://helpnetsecurity.com/2026/06/11/oracle-peoplesoft-under-attack-cve-2026-35273/
- Google Cloud 위협 인텔리전스(GTIG), ShinyHunters targets education sector with Oracle exploit (2026.6.11): https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit

---
원본: 2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월) 5장·부록 C
