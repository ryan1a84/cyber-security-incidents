# 2026년 해외 보안사고 기록 (건별)

보고서 "2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월)" 5장 비교와 부록 C에 쓴 해외 사고를 한 건씩 저장한 기록입니다. 해외 게임사 사고 23건 기록도 이 폴더에 있고, 그 목록은 [상위 README](../README.md) 표에 국내 사고와 함께 있습니다.

- 해외 422건: 북미 152, 아태·중동 117, 유럽 97, 캠페인 56
- 라이선스: CC BY 4.0. 활용할 때는 출처를 꼭 표기해 주세요. 방법은 [상위 README](../README.md#라이선스와-출처-표기)에 있습니다.
- 기준일: 2026-12-16 (공개일 기준, 최신순)
- 수집 범위: 회사·기관이 확인했거나 주요 매체가 보도한 사고. 공격자 주장만 있는 건은 넣지 않았습니다. 국내처럼 전수는 아닙니다.
- 파일 형식·분류 기준은 [상위 README](../README.md)와 같습니다. 해외 기록에는 `region`(북미/유럽/아태·중동/캠페인), `country`, `ransomware`, `chain`(한 업체 침해로 여러 곳 피해) 필드가 더 있습니다.

## 목록

| 공개일 | 대상 | 지역 | 공격 비용 | 최초 침투 경로 | 무너진 통제 | 기록 |
|---|---|---|---|---|---|---|
| 12.14 | Wizz Air (항공, 헝가리) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1214-WIZZ-AIR](INC-2026-1214-WIZZ-AIR_KR.md) |
| 12.14 | 미국 주 정부 실업수당·결제 시스템 연쇄 공격 (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1214-US-STATES-UI-SYSTEMS](INC-2026-1214-US-STATES-UI-SYSTEMS_KR.md) |
| 12.12 | LOT 폴란드항공 (폴란드) | 유럽 | 중간 | 계정·키 사용 | 협력사·클라우드 접근 | [INC-2026-1212-LOT-POLISH-AIRLINES](INC-2026-1212-LOT-POLISH-AIRLINES_KR.md) |
| 12.11 | 미국 국무부 (해외 근무자 지급 시스템, 미국) | 북미 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1211-US-STATE-DEPT-PAYMENT](INC-2026-1211-US-STATE-DEPT-PAYMENT_KR.md) |
| 12.11 | RadNet (미국) | 북미 | 낮음(추정) | 웹·API 직접 공략 | 패치 | [INC-2026-1211-RADNET](INC-2026-1211-RADNET_KR.md) |
| 12.11 | Avant (온라인 대출, 미국) | 북미 | 중간 | 계정·키 사용 | 협력사·클라우드 접근 | [INC-2026-1211-AVANT](INC-2026-1211-AVANT_KR.md) |
| 12.11 | APEXX Global 경유 항공사 (Ryanair·Jet2·Virgin Atlantic) (영국·아일랜드) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1211-APEXX-AIRLINES](INC-2026-1211-APEXX-AIRLINES_KR.md) |
| 12.10 | DHL Group (독일) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 (추정) | [INC-2026-1210-DHL](INC-2026-1210-DHL_KR.md) |
| 12.10 | Deloitte US (급여 데이터, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1210-DELOITTE-US-PAYROLL](INC-2026-1210-DELOITTE-US-PAYROLL_KR.md) |
| 12.10 | 창이공항 그룹 (Changi Airport Group, 싱가포르) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1210-CHANGI-AIRPORT](INC-2026-1210-CHANGI-AIRPORT_KR.md) |
| 12.09 | Hargreaves Lansdown (영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1209-HARGREAVES-LANSDOWN](INC-2026-1209-HARGREAVES-LANSDOWN_KR.md) |
| 12.08 | NemesIIS(.NET·IIS 원격 코드 실행) 대량 악용 (미국 등 여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-1208-NEMESIIS-CVE-2026-142748](INC-2026-1208-NEMESIIS-CVE-2026-142748_KR.md) |
| 12.08 | 몽벨 (아웃도어 온라인몰, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1208-MONTBELL](INC-2026-1208-MONTBELL_KR.md) |
| 12.08 | Australia Post (우정사업, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1208-AUSTRALIA-POST](INC-2026-1208-AUSTRALIA-POST_KR.md) |
| 12.08 | AG Insurance (벨기에) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1208-AG-INSURANCE](INC-2026-1208-AG-INSURANCE_KR.md) |
| 12.07 | 세이부 HD·세이부 프린스호텔 (SEIBU PRINCE CLUB, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 인증·인가 (추정) | [INC-2026-1207-SEIBU-PRINCE-CLUB](INC-2026-1207-SEIBU-PRINCE-CLUB_KR.md) |
| 12.07 | Nestlé (식품, 스위스) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1207-NESTLE](INC-2026-1207-NESTLE_KR.md) |
| 12.07 | Munich Re (ERGO·MEAG) (독일) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1207-MUNICH-RE](INC-2026-1207-MUNICH-RE_KR.md) |
| 12.07 | HashiCorp CI 봇 계정 (미국) | 캠페인 | 중간(추정) | 계정·키 사용 (추정) | 배포 무결성 | [INC-2026-1207-HASHICORP-CI](INC-2026-1207-HASHICORP-CI_KR.md) |
| 12.06 | Liberty Mutual (주택보험 사진 제출 위탁사, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1206-LIBERTY-MUTUAL-PHOTO-VENDOR](INC-2026-1206-LIBERTY-MUTUAL-PHOTO-VENDOR_KR.md) |
| 12.04 | Woolworths (유통, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1204-WOOLWORTHS](INC-2026-1204-WOOLWORTHS_KR.md) |
| 12.04 | 유엔난민기구 UNHCR (난민 보건정보시스템 iRHIS, 국제기구) | 유럽 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1204-UNHCR-IRHIS](INC-2026-1204-UNHCR-IRHIS_KR.md) |
| 12.04 | NRG Energy (전력·에너지, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1204-NRG-ENERGY](INC-2026-1204-NRG-ENERGY_KR.md) |
| 12.04 | Monash IVF (난임 치료, 호주) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-1204-MONASH-IVF](INC-2026-1204-MONASH-IVF_KR.md) |
| 12.04 | Mixpanel (제품 분석 SaaS, 미국) | 북미 | 낮음(추정) | 웹·API 직접 공략 | 패치 | [INC-2026-1204-MIXPANEL-MEDIA-UPLOAD](INC-2026-1204-MIXPANEL-MEDIA-UPLOAD_KR.md) |
| 12.03 | DoorDash (배달 플랫폼, 미국) | 북미 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1203-DOORDASH](INC-2026-1203-DOORDASH_KR.md) |
| 12.02 | Osaic Wealth (증권·자산관리, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1202-OSAIC-WEALTH](INC-2026-1202-OSAIC-WEALTH_KR.md) |
| 12.02 | 후코쿠생명 (고객 마이페이지, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1202-FUKOKU-LIFE](INC-2026-1202-FUKOKU-LIFE_KR.md) |
| 12.02 | Foxconn (훙하이정밀, 대만) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1202-FOXCONN-WHITEARMOR](INC-2026-1202-FOXCONN-WHITEARMOR_KR.md) |
| 12.01 | Bazaarvoice 경유 리테일러 (HEMA·dm·Noel Leeming 등) (네덜란드·독일 등) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1201-BAZAARVOICE](INC-2026-1201-BAZAARVOICE_KR.md) |
| 11.29 | JERA (발전, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1129-JERA](INC-2026-1129-JERA_KR.md) |
| 11.27 | 영국 노동연금부(DWP) (영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1127-UK-DWP](INC-2026-1127-UK-DWP_KR.md) |
| 11.27 | Octopus (교통카드·결제, 홍콩) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1127-OCTOPUS](INC-2026-1127-OCTOPUS_KR.md) |
| 11.26 | Flight Centre (여행, 호주) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 (추정) | [INC-2026-1126-FLIGHT-CENTRE](INC-2026-1126-FLIGHT-CENTRE_KR.md) |
| 11.25 | Inovim 경유 플랑드르 지자체 80여 곳 이상 (벨기에) | 유럽 | 낮음 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1125-INOVIM-FLANDERS](INC-2026-1125-INOVIM-FLANDERS_KR.md) |
| 11.25 | 1Password (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1125-1PASSWORD](INC-2026-1125-1PASSWORD_KR.md) |
| 11.24 | Todoist (할 일 관리 SaaS, Doist) | 캠페인 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1124-TODOIST](INC-2026-1124-TODOIST_KR.md) |
| 11.24 | Radware (Cloud WAF 관리 API, 이스라엘) | 아태·중동 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-1124-RADWARE-CLOUD-WAF](INC-2026-1124-RADWARE-CLOUD-WAF_KR.md) |
| 11.24 | Rackspace Spot (쿠버네티스 플랫폼, 미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1124-RACKSPACE-SPOT](INC-2026-1124-RACKSPACE-SPOT_KR.md) |
| 11.24 | JAXA (지구관측 데이터 공개 시스템, 일본) | 아태·중동 | 미상 | 웹·API 직접 공략 (추정) | 계정·키·세션 (추정) | [INC-2026-1124-JAXA-EO-DATA](INC-2026-1124-JAXA-EO-DATA_KR.md) |
| 11.24 | FinCEN(미 재무부) (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1124-FINCEN](INC-2026-1124-FINCEN_KR.md) |
| 11.24 | Check Point 관리서버 장악 GT13 (17개국) | 캠페인 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1124-CHECKPOINT-GT13](INC-2026-1124-CHECKPOINT-GT13_KR.md) |
| 11.24 | Best Egg (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1124-BEST-EGG](INC-2026-1124-BEST-EGG_KR.md) |
| 11.23 | 라리가 (팬 서비스 플랫폼, 스페인) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1123-LALIGA-FAN-PLATFORM](INC-2026-1123-LALIGA-FAN-PLATFORM_KR.md) |
| 11.20 | Ochsner Health (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1120-OCHSNER-HEALTH](INC-2026-1120-OCHSNER-HEALTH_KR.md) |
| 11.20 | GL.iNet GoodCloud 원격관리 (여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 (추정) | [INC-2026-1120-GLINET-GOODCLOUD](INC-2026-1120-GLINET-GOODCLOUD_KR.md) |
| 11.20 | Cleverbridge (결제 플랫폼, 독일) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1120-CLEVERBRIDGE](INC-2026-1120-CLEVERBRIDGE_KR.md) |
| 11.20 | Bell Canada (캐나다) | 북미 | 미상 | 미공개 | 자산·데이터 (추정) | [INC-2026-1120-BELL-CANADA](INC-2026-1120-BELL-CANADA_KR.md) |
| 11.19 | Monadnock Community Hospital (미국) | 북미 | 미상 | 미공개 | 가용성 (추정) | [INC-2026-1119-MONADNOCK-HOSPITAL](INC-2026-1119-MONADNOCK-HOSPITAL_KR.md) |
| 11.19 | JPMorgan·Visa·Mastercard (미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1119-JPM-VISA-MASTERCARD](INC-2026-1119-JPM-VISA-MASTERCARD_KR.md) |
| 11.19 | 유럽연합 집행위원회 HR 시스템 (EU(벨기에)) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1119-EC-HR](INC-2026-1119-EC-HR_KR.md) |
| 11.18 | 런던교통공사(TfL) (영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1118-TFL](INC-2026-1118-TFL_KR.md) |
| 11.18 | SBC Medical Group (미용 의료, 일본) | 아태·중동 | 미상 | 미공개 | 계정·키·세션 (추정) | [INC-2026-1118-SBC-MEDICAL](INC-2026-1118-SBC-MEDICAL_KR.md) |
| 11.18 | 오사키전기공업 (스마트미터 제조, 일본) | 아태·중동 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-1118-OSAKI-ELECTRIC](INC-2026-1118-OSAKI-ELECTRIC_KR.md) |
| 11.18 | 콜로라도주 myColorado 앱 (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1118-MYCOLORADO-APP](INC-2026-1118-MYCOLORADO-APP_KR.md) |
| 11.17 | Wellington IT 경유 아일랜드 신협 약 40곳 (아일랜드) | 유럽 | 낮음(추정) | 웹·API 직접 공략 | 인증·인가 (추정) | [INC-2026-1117-WELLINGTON-IT](INC-2026-1117-WELLINGTON-IT_KR.md) |
| 11.17 | 라쿠텐증권 (증권, 일본) | 아태·중동 | 낮음 | 웹·API 직접 공략 | 자산·데이터 | [INC-2026-1117-RAKUTEN-SEC](INC-2026-1117-RAKUTEN-SEC_KR.md) |
| 11.17 | Equinor (노르웨이) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1117-EQUINOR](INC-2026-1117-EQUINOR_KR.md) |
| 11.17 | Access Dental Management (치과 경영지원, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1117-ACCESS-DENTAL](INC-2026-1117-ACCESS-DENTAL_KR.md) |
| 11.16 | 이화학연구소 (슈퍼컴퓨터 후가쿠 운용계, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1116-RIKEN-FUGAKU](INC-2026-1116-RIKEN-FUGAKU_KR.md) |
| 11.16 | 플레이드 KARTE (마케팅 SaaS, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 인증·인가 (추정) | [INC-2026-1116-PLAID-KARTE](INC-2026-1116-PLAID-KARTE_KR.md) |
| 11.16 | 미쓰모아 (견적 매칭 플랫폼, 일본) | 아태·중동 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-1116-MITSUMORE](INC-2026-1116-MITSUMORE_KR.md) |
| 11.16 | Infoblox (네트워크 보안, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1116-INFOBLOX](INC-2026-1116-INFOBLOX_KR.md) |
| 11.13 | 야마다전기 (리폼 관리 시스템, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1113-YAMADA-DENKI-REFORM](INC-2026-1113-YAMADA-DENKI-REFORM_KR.md) |
| 11.13 | 마넥스증권 (계좌 개설 시스템 위탁사, 일본) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1113-MONEX-SEC-ONBOARDING](INC-2026-1113-MONEX-SEC-ONBOARDING_KR.md) |
| 11.13 | 게이세이전철 (스카이라이너 좌석 예약 시스템, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1113-KEISEI-SKYLINER](INC-2026-1113-KEISEI-SKYLINER_KR.md) |
| 11.13 | ARTEX AI 침투 캠페인 (여러 나라) | 캠페인 | 낮음 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1113-ARTEX-FBI](INC-2026-1113-ARTEX-FBI_KR.md) |
| 11.12 | Quantum Systems (독일 군용 드론) (독일) | 유럽 | 미상 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-1112-QUANTUM-SYSTEMS](INC-2026-1112-QUANTUM-SYSTEMS_KR.md) |
| 11.12 | Premise Health (미국) | 북미 | 낮음(추정) | 계정·키 사용 | 계정·키·세션 (추정) | [INC-2026-1112-PREMISE-HEALTH](INC-2026-1112-PREMISE-HEALTH_KR.md) |
| 11.12 | N-able N-central 4EverAble2Shell (여러 나라) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-1112-NABLE-NCENTRAL](INC-2026-1112-NABLE-NCENTRAL_KR.md) |
| 11.12 | Expedia (미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1112-EXPEDIA](INC-2026-1112-EXPEDIA_KR.md) |
| 11.12 | BossAI AI 에이전트 공격 (대만·멕시코·태국 등 11개국) | 캠페인 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1112-BOSSAI-CAMPAIGN](INC-2026-1112-BOSSAI-CAMPAIGN_KR.md) |
| 11.12 | Apify (웹 스크래핑 플랫폼, 체코) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1112-APIFY](INC-2026-1112-APIFY_KR.md) |
| 11.11 | ConnectWise ScreenConnect 경유 MSP (여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 (추정) | [INC-2026-1111-SCREENCONNECT-MSP](INC-2026-1111-SCREENCONNECT-MSP_KR.md) |
| 11.11 | Maersk (인수 기업 레거시 시스템) (덴마크) | 유럽 | 미상 | 미공개 | 자산·데이터 (추정) | [INC-2026-1111-MAERSK](INC-2026-1111-MAERSK_KR.md) |
| 11.11 | 덴쓰 디지털 TONARIWA (마케팅 플랫폼, 일본) | 아태·중동 | 낮음 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1111-DENTSU-DIGITAL-TONARIWA](INC-2026-1111-DENTSU-DIGITAL-TONARIWA_KR.md) |
| 11.10 | 일본상공회의소 (인터넷 시험 관리 시스템, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1110-JCCI-NET-EXAM](INC-2026-1110-JCCI-NET-EXAM_KR.md) |
| 11.09 | York University (캐나다) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1109-YORK-UNIV](INC-2026-1109-YORK-UNIV_KR.md) |
| 11.09 | Vanderbilt University (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1109-VANDERBILT-UNIV](INC-2026-1109-VANDERBILT-UNIV_KR.md) |
| 11.09 | 셰어풀 (단기 근무 매칭, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1109-SHAREFUL](INC-2026-1109-SHAREFUL_KR.md) |
| 11.09 | Qubole 신뢰 AWS 역할 악용 (여러 고객사, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1109-QUBOLE-AWS-ROLE](INC-2026-1109-QUBOLE-AWS-ROLE_KR.md) |
| 11.09 | 니토리 (가구·생활용품, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1109-NITORI](INC-2026-1109-NITORI_KR.md) |
| 11.09 | Frontline Education (학교 행정 SW, 미국) | 북미 | 미상 | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1109-FRONTLINE-EDUCATION](INC-2026-1109-FRONTLINE-EDUCATION_KR.md) |
| 11.09 | Beget (호스팅, 러시아) | 유럽 | 미상 | 미공개 | 가용성 (추정) | [INC-2026-1109-BEGET-WIPER](INC-2026-1109-BEGET-WIPER_KR.md) |
| 11.06 | Amplifon Americas (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1106-AMPLIFON-AMERICAS](INC-2026-1106-AMPLIFON-AMERICAS_KR.md) |
| 11.05 | OpenSSH SSHole (여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-1105-OPENSSH-SSHOLE](INC-2026-1105-OPENSSH-SSHOLE_KR.md) |
| 11.05 | DigiCert (미국) | 북미 | 낮음 | 웹·API 직접 공략 | 자산·데이터 | [INC-2026-1105-DIGICERT](INC-2026-1105-DIGICERT_KR.md) |
| 11.04 | RevSpring (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1104-REVSPRING](INC-2026-1104-REVSPRING_KR.md) |
| 11.04 | Crédit Mutuel Arkéa (프랑스) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1104-CM-ARKEA](INC-2026-1104-CM-ARKEA_KR.md) |
| 11.03 | Zyxel GS1900 스위치 제로데이 (48개국) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-1103-ZYXEL-GS1900-ZERODAY](INC-2026-1103-ZYXEL-GS1900-ZERODAY_KR.md) |
| 11.03 | Opsshield cPGuard 업데이트 서버 (여러 나라) | 캠페인 | 낮음(추정) | 웹·API 직접 공략 | 배포 무결성 | [INC-2026-1103-OPSSHIELD-CPGUARD](INC-2026-1103-OPSSHIELD-CPGUARD_KR.md) |
| 11.03 | Norad 보조금 신청 포털 (노르웨이) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1103-NORAD-GRANT-PORTAL](INC-2026-1103-NORAD-GRANT-PORTAL_KR.md) |
| 11.02 | WorkOS (미국) | 북미 | 낮음 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1102-WORKOS](INC-2026-1102-WORKOS_KR.md) |
| 11.02 | 우크라이나 공습경보 앱 (우크라이나) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1102-UKRAINE-AIR-ALERT-APP](INC-2026-1102-UKRAINE-AIR-ALERT-APP_KR.md) |
| 11.02 | 노지마 (가전 유통, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1102-NOJIMA](INC-2026-1102-NOJIMA_KR.md) |
| 11.02 | Mercado Bitcoin (가상자산 거래소, 브라질) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1102-MERCADO-BITCOIN](INC-2026-1102-MERCADO-BITCOIN_KR.md) |
| 10.30 | 료힌케이카쿠 (무인양품, 일본) | 아태·중동 | 미상 | 미공개 | 자산·데이터 | [INC-2026-1030-RYOHIN-KEIKAKU](INC-2026-1030-RYOHIN-KEIKAKU_KR.md) |
| 10.29 | Revolve (패션 이커머스, 미국) | 북미 | 낮음(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-1029-REVOLVE](INC-2026-1029-REVOLVE_KR.md) |
| 10.29 | Polymarket (예측시장, 외부 스크립트 DebugBear 경유, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-1029-POLYMARKET-DEBUGBEAR](INC-2026-1029-POLYMARKET-DEBUGBEAR_KR.md) |
| 10.29 | 플로리다주 교육부(학자금 포털) (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1029-FLDOE-FINAID](INC-2026-1029-FLDOE-FINAID_KR.md) |
| 10.29 | 바이낸스 (가상자산 거래소, 글로벌) | 아태·중동 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-1029-BINANCE](INC-2026-1029-BINANCE_KR.md) |
| 10.29 | 아라라 (메일 발송 SaaS, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-1029-ARARA](INC-2026-1029-ARARA_KR.md) |
| 10.29 | Amadeus 경유 항공사 (일본·홍콩·싱가포르·말레이시아) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1029-AMADEUS-ASIA-AIRLINES](INC-2026-1029-AMADEUS-ASIA-AIRLINES_KR.md) |
| 10.27 | 소니 네트워크 커뮤니케이션즈 (So-net·plala, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1027-SONY-NETWORK-COMM](INC-2026-1027-SONY-NETWORK-COMM_KR.md) |
| 10.26 | UNM Health (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1026-UNM-HEALTH](INC-2026-1026-UNM-HEALTH_KR.md) |
| 10.23 | 코펜하겐대학교 (덴마크) | 유럽 | 미상 | 미공개 | 자산·데이터 (추정) | [INC-2026-1023-UCPH](INC-2026-1023-UCPH_KR.md) |
| 10.23 | ENGIE (프랑스) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1023-ENGIE](INC-2026-1023-ENGIE_KR.md) |
| 10.22 | Railway (클라우드 배포 플랫폼, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1022-RAILWAY](INC-2026-1022-RAILWAY_KR.md) |
| 10.22 | Quest Diagnostics (임상검사, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1022-QUEST-DIAGNOSTICS](INC-2026-1022-QUEST-DIAGNOSTICS_KR.md) |
| 10.21 | SBI 인도국가은행 (은행, 인도) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1021-SBI](INC-2026-1021-SBI_KR.md) |
| 10.21 | LiteLLM 공급망 PyPI·Docker (여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-1021-LITELLM-SUPPLY-CHAIN](INC-2026-1021-LITELLM-SUPPLY-CHAIN_KR.md) |
| 10.20 | Zeabur (개발자 호스팅 플랫폼, 대만 추정) | 아태·중동 | 낮음 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1020-ZEABUR](INC-2026-1020-ZEABUR_KR.md) |
| 10.20 | GMO인터넷 (오나마에닷컴 데스크톱 클라우드, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1020-GMO-ONAMAE-DESKTOP-CLOUD](INC-2026-1020-GMO-ONAMAE-DESKTOP-CLOUD_KR.md) |
| 10.20 | Central Ohio Primary Care (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1020-COPC](INC-2026-1020-COPC_KR.md) |
| 10.19 | 유미르링크 (메일 발송 SaaS, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-1019-YMIRLINK](INC-2026-1019-YMIRLINK_KR.md) |
| 10.19 | TeamUpdraft 고객 DB → UpdraftCentral 키로 워드프레스 사이트 백도어 (여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 계정·키·세션 | [INC-2026-1019-TEAMUPDRAFT-UPDRAFTCENTRAL](INC-2026-1019-TEAMUPDRAFT-UPDRAFTCENTRAL_KR.md) |
| 10.19 | 닛케이 (개발 시스템, 일본) | 아태·중동 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1019-NIKKEI-DEV-SYSTEM](INC-2026-1019-NIKKEI-DEV-SYSTEM_KR.md) |
| 10.19 | FirstVDS (호스팅, 러시아) | 유럽 | 높음(추정) | 웹·API 직접 공략 | 자산·데이터 (추정) | [INC-2026-1019-FIRSTVDS](INC-2026-1019-FIRSTVDS_KR.md) |
| 10.19 | Cairn AI 에이전트 웹 공격 (미국·캐나다·호주·일본) | 캠페인 | 낮음(추정) | 웹·API 직접 공략 | 인증·인가 (추정) | [INC-2026-1019-CAIRN-AI-AGENT](INC-2026-1019-CAIRN-AI-AGENT_KR.md) |
| 10.17 | Plex2Shell (여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-1017-PLEX2SHELL](INC-2026-1017-PLEX2SHELL_KR.md) |
| 10.17 | 나폴레옹 퍼디스 (위탁 업체 Retail Express, 호주) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1017-NAPOLEON-PERDIS](INC-2026-1017-NAPOLEON-PERDIS_KR.md) |
| 10.17 | ConnectWise Cloud Backup → M365 테넌트 (여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1017-CONNECTWISE-CLOUD-BACKUP](INC-2026-1017-CONNECTWISE-CLOUD-BACKUP_KR.md) |
| 10.16 | 팬클·아테니아 (화장품 온라인몰, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1016-FANCL-ATTENIR](INC-2026-1016-FANCL-ATTENIR_KR.md) |
| 10.16 | 캘리포니아주 교육부 (위탁 시험기관 ETS, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 계정·키·세션 | [INC-2026-1016-CA-DOE-ETS](INC-2026-1016-CA-DOE-ETS_KR.md) |
| 10.16 | 91APP (커머스 SaaS, 대만) | 아태·중동 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-1016-91APP](INC-2026-1016-91APP_KR.md) |
| 10.15 | 소스넥스트 (소프트웨어 판매, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 인증·인가 (추정) | [INC-2026-1015-SOURCENEXT](INC-2026-1015-SOURCENEXT_KR.md) |
| 10.15 | BK재팬 (버거킹 재팬, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1015-BURGER-KING-JAPAN](INC-2026-1015-BURGER-KING-JAPAN_KR.md) |
| 10.15 | BeyondTrust → vCenter 제로데이 체인 Armory Castle (여러 나라) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-1015-ARMORY-CASTLE-VCENTER](INC-2026-1015-ARMORY-CASTLE-VCENTER_KR.md) |
| 10.13 | Ivanti Connect Secure 제로데이 (여러 나라) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-1013-IVANTI-ICS-ZERODAY](INC-2026-1013-IVANTI-ICS-ZERODAY_KR.md) |
| 10.12 | 유럽 마트·혈액원 냉장설비 조작 (프랑스 등 10개국) | 캠페인 | 낮음 | 웹·API 직접 공략 (추정) | 자산·데이터 | [INC-2026-1012-EU-FRIDGE-CONTROLLERS](INC-2026-1012-EU-FRIDGE-CONTROLLERS_KR.md) |
| 10.12 | Ahold Delhaize (네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-1012-AHOLD-DELHAIZE](INC-2026-1012-AHOLD-DELHAIZE_KR.md) |
| 10.09 | 어드벤처 (항공권 예약 스카이티켓, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1009-SKYTICKET](INC-2026-1009-SKYTICKET_KR.md) |
| 10.09 | Ricardo (SMG 온라인 마켓, 스위스) | 유럽 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-1009-RICARDO-SMG](INC-2026-1009-RICARDO-SMG_KR.md) |
| 10.09 | Fireworks AI 경유 (Uber·Notion·Cursor 등) (미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1009-FIREWORKS-AI](INC-2026-1009-FIREWORKS-AI_KR.md) |
| 10.09 | 북오프 그룹 홀딩스 (중고 유통, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1009-BOOKOFF](INC-2026-1009-BOOKOFF_KR.md) |
| 10.08 | PK Softech 경유 스위스 연기금(Publica 등) (스위스) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1008-PK-SOFTECH-PUBLICA](INC-2026-1008-PK-SOFTECH-PUBLICA_KR.md) |
| 10.08 | 유저베이스 (NewsPicks, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1008-NEWSPICKS-USERBASE](INC-2026-1008-NEWSPICKS-USERBASE_KR.md) |
| 10.08 | 로손 (편의점, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1008-LAWSON](INC-2026-1008-LAWSON_KR.md) |
| 10.08 | Double Counter (디스코드 인증 봇, 프랑스) | 유럽 | 낮음 | 웹·API 직접 공략 | 자산·데이터 | [INC-2026-1008-DOUBLE-COUNTER](INC-2026-1008-DOUBLE-COUNTER_KR.md) |
| 10.08 | 다이이치코쇼 (위탁사 닛폰컬럼비아, 일본) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1008-DAIICHI-KOSHO-NCG](INC-2026-1008-DAIICHI-KOSHO-NCG_KR.md) |
| 10.07 | IDC프론티어 (클라우드, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-1007-IDC-FRONTIER](INC-2026-1007-IDC-FRONTIER_KR.md) |
| 10.06 | ASOS (영국) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-1006-ASOS](INC-2026-1006-ASOS_KR.md) |
| 10.05 | 모노가타리코퍼레이션 (야키니쿠킹 앱, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1005-YAKINIKU-KING](INC-2026-1005-YAKINIKU-KING_KR.md) |
| 10.05 | 일리노이대 시카고 의과대학 (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1005-UIC-MEDICINE](INC-2026-1005-UIC-MEDICINE_KR.md) |
| 10.05 | Southern Company (전력, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-1005-SOUTHERN-COMPANY](INC-2026-1005-SOUTHERN-COMPANY_KR.md) |
| 10.05 | 오사카공립대학 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-1005-OSAKA-METRO-UNIV](INC-2026-1005-OSAKA-METRO-UNIV_KR.md) |
| 10.05 | 덴마크 중앙주민등록부(CPR) (덴마크) | 유럽 | 중간(추정) | 계정·키 사용 (추정) | 협력사·클라우드 접근 (추정) | [INC-2026-1005-DENMARK-CPR](INC-2026-1005-DENMARK-CPR_KR.md) |
| 10.05 | 다이와증권 (위탁사 스칼라커뮤니케이션즈, 일본) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-1005-DAIWA-SCALA](INC-2026-1005-DAIWA-SCALA_KR.md) |
| 10.04 | 닛케이 (직원 구글·MS 메일 계정, 일본) | 아태·중동 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-1004-NIKKEI-MAIL-ACCOUNTS](INC-2026-1004-NIKKEI-MAIL-ACCOUNTS_KR.md) |
| 10.02 | Warlock 랜섬웨어 SharePoint 악용 (포르투갈어·스페인어권 여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-1002-WARLOCK-SHAREPOINT](INC-2026-1002-WARLOCK-SHAREPOINT_KR.md) |
| 09.25 | 타임즈카 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0925-TIMES-CAR](INC-2026-0925-TIMES-CAR_KR.md) |
| 09.24 | Bitget 암호화폐 거래소 (아시아) | 아태·중동 | 높음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0924-BITGET](INC-2026-0924-BITGET_KR.md) |
| 09.19 | 뮌헨대학교(LMU) 학생 등록 시스템 (독일) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0919-LMU-MUNICH](INC-2026-0919-LMU-MUNICH_KR.md) |
| 09.18 | WaterPlum 가짜 채용 면접 캠페인 (100여 개국) | 캠페인 | 중간 | 계정·키 사용 (추정) | 배포 무결성 (추정) | [INC-2026-0918-WATERPLUM-FAKE-INTERVIEW](INC-2026-0918-WATERPLUM-FAKE-INTERVIEW_KR.md) |
| 09.18 | 미 국방인력데이터센터(DMDC) (미국) | 북미 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-0918-DOD-DMDC](INC-2026-0918-DOD-DMDC_KR.md) |
| 09.17 | BigCommerce 입점몰 (Ribon 앱 경유, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0917-BIGCOMMERCE-RIBON](INC-2026-0917-BIGCOMMERCE-RIBON_KR.md) |
| 09.16 | Gyazo (일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-0916-GYAZO](INC-2026-0916-GYAZO_KR.md) |
| 09.15 | VMware vCenter Syslog RCE 랜섬웨어 악용 (47개국) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-0915-VCENTER-SYSLOG-RANSOMWARE](INC-2026-0915-VCENTER-SYSLOG-RANSOMWARE_KR.md) |
| 09.15 | CenterPoint Energy (미국) | 북미 | 낮음(추정) | 웹·API 직접 공략 (추정) | 인증·인가 (추정) | [INC-2026-0915-CENTERPOINT](INC-2026-0915-CENTERPOINT_KR.md) |
| 09.12 | Revolut (영국) | 유럽 | 중간(추정) | 계정·키 사용 (추정) | 인증·인가 (추정) | [INC-2026-0912-REVOLUT](INC-2026-0912-REVOLUT_KR.md) |
| 09.11 | 디지털청 정부 솔루션 서비스(GSS) (일본) | 아태·중동 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-0911-JP-DIGITAL-AGENCY](INC-2026-0911-JP-DIGITAL-AGENCY_KR.md) |
| 09.09 | Brevo(메일 발송 SaaS) 경유 Trezor 등 (프랑스) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0909-BREVO-TREZOR](INC-2026-0909-BREVO-TREZOR_KR.md) |
| 09.08 | Veradigm (협력사 경유, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0908-VERADIGM](INC-2026-0908-VERADIGM_KR.md) |
| 09.08 | Greenberg Traurig 로펌 (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0908-GREENBERG-TRAURIG](INC-2026-0908-GREENBERG-TRAURIG_KR.md) |
| 09.08 | 플로리다주 도로교통국 DAVID (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0908-FLHSMV-DAVID](INC-2026-0908-FLHSMV-DAVID_KR.md) |
| 09.07 | 스프링필드 공립학교 (매사추세츠, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0907-SPRINGFIELD-SCHOOLS](INC-2026-0907-SPRINGFIELD-SCHOOLS_KR.md) |
| 09.07 | 에버렛시청 (매사추세츠, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0907-EVERETT-CITY](INC-2026-0907-EVERETT-CITY_KR.md) |
| 09.05 | Mathspace (호주) | 아태·중동 | 높음(추정) | 웹·API 직접 공략 | 인증·인가 (추정) | [INC-2026-0905-MATHSPACE](INC-2026-0905-MATHSPACE_KR.md) |
| 09.05 | JetBrains Cadence (체코) | 유럽 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-0905-JETBRAINS-CADENCE](INC-2026-0905-JETBRAINS-CADENCE_KR.md) |
| 09.03 | Quinn Emanuel 로펌 (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0903-QUINN-EMANUEL](INC-2026-0903-QUINN-EMANUEL_KR.md) |
| 09.01 | Novocure (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0901-NOVOCURE](INC-2026-0901-NOVOCURE_KR.md) |
| 09.01 | IDScan.net (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0901-IDSCAN](INC-2026-0901-IDSCAN_KR.md) |
| 08.28 | 맥케슨 (의약품 유통·헬스케어 IT, 미국) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0828-MCKESSON](INC-2026-0828-MCKESSON_KR.md) |
| 08.27 | 맨체스터 공항 그룹 MAG (맨체스터·스탠스테드·이스트미들랜즈, 영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0827-MAG-AIRPORTS](INC-2026-0827-MAG-AIRPORTS_KR.md) |
| 08.27 | 미국 주류·담배·화기단속국 ATF (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0827-ATF](INC-2026-0827-ATF_KR.md) |
| 08.26 | 보스턴 사이언티픽 (의료기기, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0826-BOSTON-SCIENTIFIC](INC-2026-0826-BOSTON-SCIENTIFIC_KR.md) |
| 08.25 | 로스앤젤레스 카운티 미술관 LACMA (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0825-LACMA](INC-2026-0825-LACMA_KR.md) |
| 08.24 | Nutex Health (병원 운영사, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0824-NUTEX-HEALTH](INC-2026-0824-NUTEX-HEALTH_KR.md) |
| 08.21 | Zimbra 메일 서버 SNMP 취약점 CVE-2026-73570 대량 악용 (여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-0821-ZIMBRA-SNMP](INC-2026-0821-ZIMBRA-SNMP_KR.md) |
| 08.21 | 토론토 아동병원 SickKids (캐나다) | 북미 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-0821-SICKKIDS](INC-2026-0821-SICKKIDS_KR.md) |
| 08.21 | 아폴로 글로벌 매니지먼트 (사모펀드, 미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0821-APOLLO](INC-2026-0821-APOLLO_KR.md) |
| 08.20 | Alation (데이터 카탈로그·AI 데이터 SaaS, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0820-ALATION](INC-2026-0820-ALATION_KR.md) |
| 08.17 | 텍사스대 샌안토니오 UTSA (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0817-UTSA](INC-2026-0817-UTSA_KR.md) |
| 08.17 | 사쿠라인터넷 (클라우드·호스팅, 일본) | 아태·중동 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0817-SAKURA-INTERNET](INC-2026-0817-SAKURA-INTERNET_KR.md) |
| 08.16 | SafePal (가상자산 하드웨어 지갑, 국가 미상) | 캠페인 | 낮음(추정) | 웹·API 직접 공략 | 인증·인가 (추정) | [INC-2026-0816-SAFEPAL](INC-2026-0816-SAFEPAL_KR.md) |
| 08.16 | Bits of Gold (가상자산 중개, 이스라엘) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0816-BITS-OF-GOLD](INC-2026-0816-BITS-OF-GOLD_KR.md) |
| 08.16 | 오버외스터라이히주 노동회의소 AK OÖ (오스트리아) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0816-AK-OOE](INC-2026-0816-AK-OOE_KR.md) |
| 08.14 | Heights Finance (소비자 대출, 미국) | 북미 | 중간(추정) | 협력사·클라우드 경유 | 협력사·클라우드 접근 (추정) | [INC-2026-0814-HEIGHTS-FINANCE](INC-2026-0814-HEIGHTS-FINANCE_KR.md) |
| 08.14 | 프랑스 재정경제부 공공재정총국 DGFiP (프랑스) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0814-FRANCE-DGFIP](INC-2026-0814-FRANCE-DGFIP_KR.md) |
| 08.13 | Trezor (하드웨어 지갑, 물류사 ShipMonk 경유, 체코) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0813-TREZOR-SHIPMONK](INC-2026-0813-TREZOR-SHIPMONK_KR.md) |
| 08.13 | 라트비아 도로교통안전국 CSDD (라트비아) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0813-LATVIA-CSDD](INC-2026-0813-LATVIA-CSDD_KR.md) |
| 08.12 | 대만 정부기관 (AI 에이전트 활용 공격, 대만) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0812-TAIWAN-GOV-AI](INC-2026-0812-TAIWAN-GOV-AI_KR.md) |
| 08.12 | 'City-Forum' Salesforce·ServiceNow 게스트 포털 데이터 탈취 캠페인 (여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0812-CITY-FORUM](INC-2026-0812-CITY-FORUM_KR.md) |
| 08.11 | Wesco (산업 유통, 미국) | 북미 | 중간(추정) | 협력사·클라우드 경유 (추정) | 협력사·클라우드 접근 (추정) | [INC-2026-0811-WESCO](INC-2026-0811-WESCO_KR.md) |
| 08.10 | REXT (WonderGOO·신세이도·JEANS MATE 운영 소매, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0810-REXT](INC-2026-0810-REXT_KR.md) |
| 08.10 | MyDr (전자의무기록 플랫폼, 폴란드) | 유럽 | 낮음(추정) | 웹·API 직접 공략 (추정) | 계정·키·세션 (추정) | [INC-2026-0810-MYDR](INC-2026-0810-MYDR_KR.md) |
| 08.08 | TrueConf 서버 취약점 악용 백도어 설치 파일 유포 (Head Mare, 러시아) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-0808-TRUECONF-HEADMARE](INC-2026-0808-TRUECONF-HEADMARE_KR.md) |
| 08.08 | 폴란드 소규모 열병합발전소 (사설 APN 경유 OT 공격, 폴란드) | 유럽 | 낮음 | 웹·API 직접 공략 (추정) | 인증·인가 (추정) | [INC-2026-0808-POLAND-CHP-APN](INC-2026-0808-POLAND-CHP-APN_KR.md) |
| 08.07 | 리바이스 Levi Strauss & Co. (의류, 미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0807-LEVI-STRAUSS](INC-2026-0807-LEVI-STRAUSS_KR.md) |
| 08.07 | Fidelity Services Group (민간 보안업체, 남아프리카공화국) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0807-FIDELITY-SERVICES](INC-2026-0807-FIDELITY-SERVICES_KR.md) |
| 08.06 | 스위스 연방 정보통신청 BIT (SharePoint 서버, 스위스) | 유럽 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-0806-SWISS-BIT-SHAREPOINT](INC-2026-0806-SWISS-BIT-SHAREPOINT_KR.md) |
| 08.06 | UNC6671 헬프데스크 보이스피싱 캠페인 (Point72 등 월가 헤지펀드, 미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0806-HEDGEFUND-VISHING](INC-2026-0806-HEDGEFUND-VISHING_KR.md) |
| 08.06 | Framework (노트북 제조사, Metabase 경유, 미국) | 북미 | 높음 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0806-FRAMEWORK-METABASE](INC-2026-0806-FRAMEWORK-METABASE_KR.md) |
| 08.06 | CEC 시이시 (IT 서비스·데이터센터, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0806-CEC-DATACENTER](INC-2026-0806-CEC-DATACENTER_KR.md) |
| 08.05 | 노스캐롤라이나 항만청 (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0805-NC-PORTS](INC-2026-0805-NC-PORTS_KR.md) |
| 08.05 | CEVA Logistics 경유 유럽 유통사 (bol·De Bijenkorf·Valve 등, 네덜란드 등) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0805-CEVA-LOGISTICS](INC-2026-0805-CEVA-LOGISTICS_KR.md) |
| 08.04 | 조지아주 수도사업자 Columbus Water Works·Clayton County Water Authority (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0804-GA-WATER-UTILITIES](INC-2026-0804-GA-WATER-UTILITIES_KR.md) |
| 08.04 | Beacon CRM 경유 영국 자선단체 (영국) | 유럽 | 낮음(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0804-BEACON-CRM](INC-2026-0804-BEACON-CRM_KR.md) |
| 08.03 | 경찰 법률 데이터베이스 PNLD (영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0803-UK-PNLD](INC-2026-0803-UK-PNLD_KR.md) |
| 08.02 | 헝가리 국고청 Magyar Államkincstár (농업·농촌개발 지급기관, 헝가리) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0802-HU-STATE-TREASURY](INC-2026-0802-HU-STATE-TREASURY_KR.md) |
| 08.01 | Eストアー (쇼핑몰 구축 SaaS 숍서브, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0801-ESTORE-SHOPSERVE](INC-2026-0801-ESTORE-SHOPSERVE_KR.md) |
| 07.30 | 빅토리아주 법원행정처 (Court Services Victoria, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0730-COURT-SERVICES-VICTORIA](INC-2026-0730-COURT-SERVICES-VICTORIA_KR.md) |
| 07.29 | 영국 교육부 (DfE, 영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0729-UK-DFE](INC-2026-0729-UK-DFE_KR.md) |
| 07.29 | 루마니아 교정청 (ANP, 루마니아) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0729-ROMANIA-PRISONS-ANP](INC-2026-0729-ROMANIA-PRISONS-ANP_KR.md) |
| 07.29 | 아날로그 디바이스 (Analog Devices, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0729-ANALOG-DEVICES](INC-2026-0729-ANALOG-DEVICES_KR.md) |
| 07.28 | 루마니아 지적·부동산등기청 (ANCPI, 루마니아) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0728-ROMANIA-ANCPI](INC-2026-0728-ROMANIA-ANCPI_KR.md) |
| 07.27 | 미네소타주 상수도 30여 곳 (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0727-MINNESOTA-WATER-OT](INC-2026-0727-MINNESOTA-WATER-OT_KR.md) |
| 07.27 | 뱅크 오브 바로다 (Bank of Baroda, 인도) | 아태·중동 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0727-BANK-OF-BARODA](INC-2026-0727-BANK-OF-BARODA_KR.md) |
| 07.27 | 앤메드 (AnMed, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0727-ANMED](INC-2026-0727-ANMED_KR.md) |
| 07.24 | 티알프 빙상경기장 (Thialf, 네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0724-THIALF](INC-2026-0724-THIALF_KR.md) |
| 07.24 | 온트랙 (OnTrac·LaserShip, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0724-ONTRAC](INC-2026-0724-ONTRAC_KR.md) |
| 07.23 | 언리미티드 테크놀로지 시스템즈 (UTS, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0723-UNLIMITED-TECHNOLOGY-SYSTEMS](INC-2026-0723-UNLIMITED-TECHNOLOGY-SYSTEMS_KR.md) |
| 07.23 | 다우니스 컬렉터블스 (Downies, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0723-DOWNIES-COLLECTABLES](INC-2026-0723-DOWNIES-COLLECTABLES_KR.md) |
| 07.22 | 업바운드 그룹 (Upbound·Acima, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0722-UPBOUND-ACIMA](INC-2026-0722-UPBOUND-ACIMA_KR.md) |
| 07.22 | 유니버시티시티 (미주리주, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0722-UNIVERSITY-CITY-MO](INC-2026-0722-UNIVERSITY-CITY-MO_KR.md) |
| 07.22 | 오리진 에너지 (Origin Energy, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0722-ORIGIN-ENERGY](INC-2026-0722-ORIGIN-ENERGY_KR.md) |
| 07.22 | PTC Windchill·FlexPLM 사용 기업 (Cl0p 추정, 여러 나라) | 캠페인 | 낮음(추정) | 웹·API 직접 공략 | 패치 | [INC-2026-0722-CLOP-PTC-WINDCHILL](INC-2026-0722-CLOP-PTC-WINDCHILL_KR.md) |
| 07.22 | 칙필레 (Chick-fil-A, 미국) | 북미 | 낮음 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0722-CHICK-FIL-A](INC-2026-0722-CHICK-FIL-A_KR.md) |
| 07.22 | 브링크스 홈 (Brinks Home, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0722-BRINKS-HOME](INC-2026-0722-BRINKS-HOME_KR.md) |
| 07.21 | 슈타들러 레일 (Stadler Rail, 스위스) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0721-STADLER-RAIL](INC-2026-0721-STADLER-RAIL_KR.md) |
| 07.20 | 크레인웨어 (Craneware, 영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0720-CRANEWARE](INC-2026-0720-CRANEWARE_KR.md) |
| 07.17 | EY (언스트앤영, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0717-EY](INC-2026-0717-EY_KR.md) |
| 07.17 | 애보트 (Abbott, 미국) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0717-ABBOTT](INC-2026-0717-ABBOTT_KR.md) |
| 07.16 | 파트너드 헬스 (Partnered Health, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0716-PARTNERED-HEALTH](INC-2026-0716-PARTNERED-HEALTH_KR.md) |
| 07.16 | 허깅페이스 (Hugging Face, 미국) | 북미 | 높음 | 웹·API 직접 공략 | 계정·키·세션 | [INC-2026-0716-HUGGING-FACE](INC-2026-0716-HUGGING-FACE_KR.md) |
| 07.16 | 페어라이프 (코카콜라 자회사, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0716-FAIRLIFE](INC-2026-0716-FAIRLIFE_KR.md) |
| 07.15 | 로열리스트 칼리지 (Loyalist College, 캐나다) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0715-LOYALIST-COLLEGE](INC-2026-0715-LOYALIST-COLLEGE_KR.md) |
| 07.15 | 그린 카운티 (조지아주, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0715-GREENE-COUNTY-GA](INC-2026-0715-GREENE-COUNTY-GA_KR.md) |
| 07.15 | AsyncAPI npm 패키지 (오픈소스, 여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 배포 무결성 | [INC-2026-0715-ASYNCAPI-NPM](INC-2026-0715-ASYNCAPI-NPM_KR.md) |
| 07.14 | 라이프라인 오스트레일리아 (Lifeline, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0714-LIFELINE-AUSTRALIA](INC-2026-0714-LIFELINE-AUSTRALIA_KR.md) |
| 07.13 | 일본교통 (Nihon Kotsu, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0713-NIHON-KOTSU](INC-2026-0713-NIHON-KOTSU_KR.md) |
| 07.13 | 니치레이 로지스틱스 그룹 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0713-NICHIREI](INC-2026-0713-NICHIREI_KR.md) |
| 07.13 | 리들 (Lidl, 독일) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0713-LIDL](INC-2026-0713-LIDL_KR.md) |
| 07.11 | Jscrambler npm 패키지 (보안 업체 배포 패키지, 여러 나라) | 캠페인 | 중간 | 계정·키 사용 | 배포 무결성 | [INC-2026-0711-JSCRAMBLER-NPM](INC-2026-0711-JSCRAMBLER-NPM_KR.md) |
| 07.10 | 로열 푸즈 (Royal Foods, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0710-ROYAL-FOODS](INC-2026-0710-ROYAL-FOODS_KR.md) |
| 07.09 | 네트워크재팬 (株式会社ネットワークジャパン, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0709-NETWORK-JAPAN](INC-2026-0709-NETWORK-JAPAN_KR.md) |
| 07.08 | AssuranceAmerica (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0708-ASSURANCEAMERICA](INC-2026-0708-ASSURANCEAMERICA_KR.md) |
| 07.08 | 액센추어 (Accenture, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0708-ACCENTURE](INC-2026-0708-ACCENTURE_KR.md) |
| 07.07 | 와사비 (株式会社ワサビ, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 (추정) | 자산·데이터 (추정) | [INC-2026-0707-WASABI-DEV-ENV](INC-2026-0707-WASABI-DEV-ENV_KR.md) |
| 07.03 | 싱가포르 토지청 (SLA, 싱가포르) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 자산·데이터 | [INC-2026-0703-SINGAPORE-LAND-AUTHORITY](INC-2026-0703-SINGAPORE-LAND-AUTHORITY_KR.md) |
| 07.02 | 메이테쓰쿄쇼 (名鉄協商, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0702-MEITETSU-KYOSHO](INC-2026-0702-MEITETSU-KYOSHO_KR.md) |
| 07.01 | MCBS (의료 청구 위탁사, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0701-MCBS](INC-2026-0701-MCBS_KR.md) |
| 07.01 | 미 국토안보부 정보공유망 (DHS HSIN, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0701-DHS-HSIN](INC-2026-0701-DHS-HSIN_KR.md) |
| 06.30 | 닛산 북미법인 (PeopleSoft 급여 시스템, 미국) | 북미 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-0630-NISSAN-NA-PEOPLESOFT](INC-2026-0630-NISSAN-NA-PEOPLESOFT_KR.md) |
| 06.30 | 무사시노대학 (학교법인 서버, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0630-MUSASHINO-UNIV](INC-2026-0630-MUSASHINO-UNIV_KR.md) |
| 06.26 | 트레니탈리아 (Trenitalia, 이탈리아) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0626-TRENITALIA](INC-2026-0626-TRENITALIA_KR.md) |
| 06.24 | 니덱 차운충 테크놀로지 (니덱 대만 자회사, 대만) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0624-NIDEC-CHAUN-CHOUNG](INC-2026-0624-NIDEC-CHAUN-CHOUNG_KR.md) |
| 06.23 | 타타 일렉트로닉스 (인도) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0623-TATA-ELECTRONICS](INC-2026-0623-TATA-ELECTRONICS_KR.md) |
| 06.23 | KDDI ISP 사업자용 메일 시스템 (@nifty·BIGLOBE·J:COM 등, 일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-0623-KDDI-ISP-MAIL](INC-2026-0623-KDDI-ISP-MAIL_KR.md) |
| 06.23 | 바자즈 오토 (인도) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0623-BAJAJ-AUTO](INC-2026-0623-BAJAJ-AUTO_KR.md) |
| 06.22 | 런던 하이드로 (London Hydro, 캐나다) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0622-LONDON-HYDRO](INC-2026-0622-LONDON-HYDRO_KR.md) |
| 06.19 | 벨기에 국가안보국 VSSE (벨기에) | 유럽 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-0619-BELGIUM-VSSE](INC-2026-0619-BELGIUM-VSSE_KR.md) |
| 06.18 | 텍사스주 공원·야생동물국 TPWD (미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0618-TEXAS-TPWD](INC-2026-0618-TEXAS-TPWD_KR.md) |
| 06.18 | ShapedPlugin 워드프레스 Pro 플러그인 업데이트 변조 (여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-0618-SHAPEDPLUGIN-WP](INC-2026-0618-SHAPEDPLUGIN-WP_KR.md) |
| 06.18 | 이스트먼 코닥 (Eastman Kodak, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0618-EASTMAN-KODAK](INC-2026-0618-EASTMAN-KODAK_KR.md) |
| 06.17 | 뉴사우스웨일스주 산불청 NSW RFS (호주) | 아태·중동 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0617-NSW-RFS](INC-2026-0617-NSW-RFS_KR.md) |
| 06.17 | Klue 경유 Salesforce 데이터 탈취 (LastPass·BeyondTrust 등, 캐나다·미국) | 캠페인 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0617-KLUE-SALESFORCE](INC-2026-0617-KLUE-SALESFORCE_KR.md) |
| 06.16 | JetBrains 마켓플레이스 악성 AI 플러그인 15종 (여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-0616-JETBRAINS-MARKETPLACE-AI-PLUGINS](INC-2026-0616-JETBRAINS-MARKETPLACE-AI-PLUGINS_KR.md) |
| 06.15 | 중국 연계 UNC6508의 REDCap 연구 서버 침해 (미국·캐나다) | 북미 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-0615-UNC6508-REDCAP](INC-2026-0615-UNC6508-REDCAP_KR.md) |
| 06.15 | iRhythm Technologies (미국) | 북미 | 중간(추정) | 협력사·클라우드 경유 (추정) | 계정·키·세션 (추정) | [INC-2026-0615-IRHYTHM](INC-2026-0615-IRHYTHM_KR.md) |
| 06.14 | 이란 4개 은행 (멜리·테자라트·사데라트·수출개발은행, 이란) | 아태·중동 | 미상 | 미공개 | 가용성 (추정) | [INC-2026-0614-IRAN-BANKS](INC-2026-0614-IRAN-BANKS_KR.md) |
| 06.13 | FortiBleed FortiGate 계정 탈취 (194개국) | 캠페인 | 낮음 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0613-FORTIBLEED](INC-2026-0613-FORTIBLEED_KR.md) |
| 06.11 | 노보 노디스크 (덴마크) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0611-NOVO-NORDISK](INC-2026-0611-NOVO-NORDISK_KR.md) |
| 06.10 | 노팅엄대학교 (영국) | 유럽 | 높음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-0610-UNIV-NOTTINGHAM](INC-2026-0610-UNIV-NOTTINGHAM_KR.md) |
| 06.10 | Oracle PeopleSoft 제로데이(CVE-2026-35273) 대량 악용 (미국 등) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-0610-ORACLE-PEOPLESOFT](INC-2026-0610-ORACLE-PEOPLESOFT_KR.md) |
| 06.10 | 맥케이 슈가 (Mackay Sugar, 호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0610-MACKAY-SUGAR](INC-2026-0610-MACKAY-SUGAR_KR.md) |
| 06.10 | 규슈대학교 (연구실 단말, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0610-KYUSHU-UNIV](INC-2026-0610-KYUSHU-UNIV_KR.md) |
| 06.09 | ServiceNow 고객 인스턴스 (무인증 API, 미국) | 북미 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0609-SERVICENOW-API](INC-2026-0609-SERVICENOW-API_KR.md) |
| 06.08 | SoFi 홍콩 증권 자회사 (홍콩) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0608-SOFI-HONG-KONG](INC-2026-0608-SOFI-HONG-KONG_KR.md) |
| 06.08 | 정부 메신저 Tchap (프랑스) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0608-FRANCE-TCHAP](INC-2026-0608-FRANCE-TCHAP_KR.md) |
| 06.05 | 마이크로소프트 GitHub 저장소 73곳 (Miasma 웜, 미국) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0605-MICROSOFT-GITHUB-MIASMA](INC-2026-0605-MICROSOFT-GITHUB-MIASMA_KR.md) |
| 06.05 | DentaQuest (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0605-DENTAQUEST](INC-2026-0605-DENTAQUEST_KR.md) |
| 06.04 | 옥스퍼드대학교 (진로 플랫폼 CareerConnect, 영국) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0604-OXFORD-CAREERCONNECT](INC-2026-0604-OXFORD-CAREERCONNECT_KR.md) |
| 06.04 | IronWorm npm 공급망 공격 (패키지 36개, 여러 나라) | 캠페인 | 중간 | 계정·키 사용 | 배포 무결성 | [INC-2026-0604-IRONWORM-NPM](INC-2026-0604-IRONWORM-NPM_KR.md) |
| 06.02 | 아틀라스 메뉴 (GTA V·CS2 치트 판매 서비스, 국가 미상) | 캠페인 | 미상 | 미공개 | 미공개 | [INC-2026-0602-ATLAS-MENU-CHEAT](INC-2026-0602-ATLAS-MENU-CHEAT_KR.md) |
| 06.01 | 레드햇 npm 패키지 (@redhat-cloud-services, Miasma 웜, 미국) | 북미 | 중간 | 계정·키 사용 | 배포 무결성 | [INC-2026-0601-REDHAT-NPM-MIASMA](INC-2026-0601-REDHAT-NPM-MIASMA_KR.md) |
| 06.01 | 이란 연계 'Ababil of Minab' 파괴 공격 (미국·이스라엘·튀르키예) | 캠페인 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0601-ABABIL-MINAB-WIPER](INC-2026-0601-ABABIL-MINAB-WIPER_KR.md) |
| 05.31 | 유엔세계식량계획 WFP 가자 자가등록 앱 (팔레스타인) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0531-WFP-GAZA](INC-2026-0531-WFP-GAZA_KR.md) |
| 05.28 | 페이텔 (교정시설 통화 서비스, 미국) | 북미 | 낮음 | 웹·API 직접 공략 | 자산·데이터 | [INC-2026-0528-PAY-TEL](INC-2026-0528-PAY-TEL_KR.md) |
| 05.26 | UK Visa Portal (영국 비자 신청 대행 사이트, 영국) | 유럽 | 낮음 | 웹·API 직접 공략 | 자산·데이터 | [INC-2026-0526-UK-VISA-PORTAL](INC-2026-0526-UK-VISA-PORTAL_KR.md) |
| 05.26 | 차터 커뮤니케이션즈 (스펙트럼, 미국) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0526-CHARTER](INC-2026-0526-CHARTER_KR.md) |
| 05.22 | 리투아니아 국가등기센터 (리투아니아) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0522-LITHUANIA-REGISTERS](INC-2026-0522-LITHUANIA-REGISTERS_KR.md) |
| 05.21 | 카디널 서비시즈 (인사·급여 대행사, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0521-CARDINAL-SERVICES](INC-2026-0521-CARDINAL-SERVICES_KR.md) |
| 05.20 | 세파스 (은행 문서 소프트웨어사, 프로스트 뱅크 고객 정보, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0520-SEFAS-FROST-BANK](INC-2026-0520-SEFAS-FROST-BANK_KR.md) |
| 05.18 | NYC 헬스+호스피털스 (뉴욕시 공공병원, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0518-NYC-HEALTH-HOSPITALS](INC-2026-0518-NYC-HEALTH-HOSPITALS_KR.md) |
| 05.15 | 토르체인 (탈중앙 크로스체인 거래 프로토콜, 스위스) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0515-THORCHAIN](INC-2026-0515-THORCHAIN_KR.md) |
| 05.15 | 레크레아 (호텔 체크인 시스템 tabiq, 일본) | 아태·중동 | 낮음 | 웹·API 직접 공략 | 자산·데이터 | [INC-2026-0515-REQREA-TABIQ](INC-2026-0515-REQREA-TABIQ_KR.md) |
| 05.14 | 시스코 카탈리스트 SD-WAN 취약점 대량 악용 (여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-0514-CISCO-SDWAN](INC-2026-0514-CISCO-SDWAN_KR.md) |
| 05.12 | 슈코다 독일 수입사 온라인숍 (독일) | 유럽 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-0512-SKODA-DE-SHOP](INC-2026-0512-SKODA-DE-SHOP_KR.md) |
| 05.12 | 폭스콘 북미 공장 (대만) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0512-FOXCONN-NA](INC-2026-0512-FOXCONN-NA_KR.md) |
| 05.12 | 아메리칸 렌딩 센터 (중소기업 대출사, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0512-AMERICAN-LENDING-CENTER](INC-2026-0512-AMERICAN-LENDING-CENTER_KR.md) |
| 05.11 | 웨스트 파마슈티컬 서비스 (의약품 포장재, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0511-WEST-PHARMA](INC-2026-0511-WEST-PHARMA_KR.md) |
| 05.11 | TanStack·Nx Console 공급망 연쇄 공격 (TeamPCP, 여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-0511-TANSTACK-SUPPLY-CHAIN](INC-2026-0511-TANSTACK-SUPPLY-CHAIN_KR.md) |
| 05.05 | 데몬 툴즈 설치 파일 변조 (AVB Disc Soft, 여러 나라) | 캠페인 | 미상 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-0505-DAEMON-TOOLS](INC-2026-0505-DAEMON-TOOLS_KR.md) |
| 05.04 | 브레인트러스트 (AI 평가 플랫폼, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0504-BRAINTRUST](INC-2026-0504-BRAINTRUST_KR.md) |
| 05.03 | 시스테미 인포르마티비 (IBM 이탈리아 자회사, 이탈리아) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0503-IBM-SISTEMI-INFORMATIVI](INC-2026-0503-IBM-SISTEMI-INFORMATIVI_KR.md) |
| 05.01 | 트렐릭스 (보안 업체, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0501-TRELLIX](INC-2026-0501-TRELLIX_KR.md) |
| 05.01 | 미디어웍스 (헝가리 친정부 언론사, 헝가리) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0501-MEDIAWORKS](INC-2026-0501-MEDIAWORKS_KR.md) |
| 05.01 | 인스트럭처 (캔버스 LMS, 미국) | 북미 | 낮음(추정) | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0501-INSTRUCTURE-CANVAS](INC-2026-0501-INSTRUCTURE-CANVAS_KR.md) |
| 04.30 | 덴소 (이탈리아·모로코 그룹사, 일본) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0430-DENSO](INC-2026-0430-DENSO_KR.md) |
| 04.28 | Checkmarx KICS 2차 변조·Bitwarden CLI npm (이스라엘) | 캠페인 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0428-CHECKMARX](INC-2026-0428-CHECKMARX_KR.md) |
| 04.24 | ADT (미국) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0424-ADT](INC-2026-0424-ADT_KR.md) |
| 04.23 | 스리랑카 재무부 (스리랑카) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0423-SRI-LANKA-MOF](INC-2026-0423-SRI-LANKA-MOF_KR.md) |
| 04.22 | Rituals (네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0422-RITUALS](INC-2026-0422-RITUALS_KR.md) |
| 04.21 | Canada Life (보험, 캐나다) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0421-CANADA-LIFE](INC-2026-0421-CANADA-LIFE_KR.md) |
| 04.21 | Adaptavist Group (아틀라시안 파트너, 영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0421-ADAPTAVIST](INC-2026-0421-ADAPTAVIST_KR.md) |
| 04.20 | France Titres (ANTS, 프랑스) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0420-FRANCE-TITRES](INC-2026-0420-FRANCE-TITRES_KR.md) |
| 04.19 | Vercel (미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0419-VERCEL](INC-2026-0419-VERCEL_KR.md) |
| 04.17 | Pricon Microelectronics (야마이치전자 자회사, 필리핀) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0417-PRICON](INC-2026-0417-PRICON_KR.md) |
| 04.16 | Shun Hing Group (파나소닉 유통, 홍콩) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0416-SHUN-HING](INC-2026-0416-SHUN-HING_KR.md) |
| 04.15 | Autovista Group (자동차 데이터, 영국) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0415-AUTOVISTA](INC-2026-0415-AUTOVISTA_KR.md) |
| 04.14 | McGraw-Hill (미국) | 북미 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0414-MCGRAW-HILL](INC-2026-0414-MCGRAW-HILL_KR.md) |
| 04.13 | Basic-Fit (네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0413-BASIC-FIT](INC-2026-0413-BASIC-FIT_KR.md) |
| 04.12 | Booking.com (네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0412-BOOKING-COM](INC-2026-0412-BOOKING-COM_KR.md) |
| 04.10 | 위노나 카운티 (미네소타주, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0410-WINONA-COUNTY](INC-2026-0410-WINONA-COUNTY_KR.md) |
| 04.08 | LA 시 검찰청 (LAPD 문서, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0408-LA-CITY-ATTORNEY](INC-2026-0408-LA-CITY-ATTORNEY_KR.md) |
| 04.08 | ChipSoft (의료 SW 공급사, 네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0408-CHIPSOFT](INC-2026-0408-CHIPSOFT_KR.md) |
| 04.08 | Bitcoin Depot (미국) | 북미 | 미상 | 미공개 | 계정·키·세션 (추정) | [INC-2026-0408-BITCOIN-DEPOT](INC-2026-0408-BITCOIN-DEPOT_KR.md) |
| 04.07 | Anodot 연동 고객사 (여러 나라) | 캠페인 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0407-ANODOT-SAAS](INC-2026-0407-ANODOT-SAAS_KR.md) |
| 04.06 | Signature Healthcare (브록턴 병원, 미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0406-SIGNATURE-HEALTHCARE](INC-2026-0406-SIGNATURE-HEALTHCARE_KR.md) |
| 04.06 | Jones Day (로펌, 미국) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0406-JONES-DAY](INC-2026-0406-JONES-DAY_KR.md) |
| 04.03 | YCC정보시스템 (지자체 위탁사, 일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0403-YCC-INFO-SYSTEM](INC-2026-0403-YCC-INFO-SYSTEM_KR.md) |
| 04.02 | Duales (송금 앱 Duc, 캐나다) | 북미 | 낮음 | 웹·API 직접 공략 | 자산·데이터 | [INC-2026-0402-DUC-APP](INC-2026-0402-DUC-APP_KR.md) |
| 04.01 | 세인트조지프 카운티 (인디애나주, 미국) | 북미 | 중간(추정) | 협력사·클라우드 경유 (추정) | 협력사·클라우드 접근 (추정) | [INC-2026-0401-ST-JOSEPH-COUNTY](INC-2026-0401-ST-JOSEPH-COUNTY_KR.md) |
| 03.31 | Mercor (AI 채용·데이터 라벨링, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-0331-MERCOR](INC-2026-0331-MERCOR_KR.md) |
| 03.30 | CareCloud (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0330-CARECLOUD](INC-2026-0330-CARECLOUD_KR.md) |
| 03.27 | 유럽연합 집행위원회 Europa 호스팅 (EU·벨기에) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0327-EUROPEAN-COMMISSION](INC-2026-0327-EUROPEAN-COMMISSION_KR.md) |
| 03.26 | AFC 아약스 (네덜란드) | 유럽 | 낮음(추정) | 웹·API 직접 공략 | 계정·키·세션 (추정) | [INC-2026-0326-AJAX](INC-2026-0326-AJAX_KR.md) |
| 03.25 | 비고 항만청 (스페인) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0325-PORT-OF-VIGO](INC-2026-0325-PORT-OF-VIGO_KR.md) |
| 03.25 | 네덜란드 경찰 (네덜란드) | 유럽 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0325-NL-POLITIE](INC-2026-0325-NL-POLITIE_KR.md) |
| 03.24 | LiteLLM PyPI 패키지 변조 (TeamPCP, 여러 나라) | 캠페인 | 중간(추정) | 계정·키 사용 (추정) | 배포 무결성 | [INC-2026-0324-LITELLM-PYPI](INC-2026-0324-LITELLM-PYPI_KR.md) |
| 03.24 | Infinite Campus (학사관리 SaaS, 미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0324-INFINITE-CAMPUS](INC-2026-0324-INFINITE-CAMPUS_KR.md) |
| 03.24 | 프랑스 교육부 COMPAS (프랑스) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0324-FR-EDUCATION-COMPAS](INC-2026-0324-FR-EDUCATION-COMPAS_KR.md) |
| 03.23 | 네덜란드 재무부 (네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0323-NL-MINFIN](INC-2026-0323-NL-MINFIN_KR.md) |
| 03.23 | 국토교통성 육아 에코홈 지원사업 사무국 서버 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0323-MLIT-KOSODATE-ECOHOME](INC-2026-0323-MLIT-KOSODATE-ECOHOME_KR.md) |
| 03.23 | Crunchyroll (미국) | 북미 | 중간(추정) | 협력사·클라우드 경유 (추정) | 협력사·클라우드 접근 (추정) | [INC-2026-0323-CRUNCHYROLL](INC-2026-0323-CRUNCHYROLL_KR.md) |
| 03.22 | Resolv Labs (USR 스테이블코인, 글로벌) | 캠페인 | 중간(추정) | 계정·키 사용 | 계정·키·세션 | [INC-2026-0322-RESOLV-USR](INC-2026-0322-RESOLV-USR_KR.md) |
| 03.19 | TeamPCP Trivy·GitHub Actions 공급망 공격 (여러 나라) | 캠페인 | 중간 | 계정·키 사용 | 배포 무결성 | [INC-2026-0319-TEAMPCP-TRIVY](INC-2026-0319-TEAMPCP-TRIVY_KR.md) |
| 03.19 | Navia Benefit Solutions (미국) | 북미 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0319-NAVIA](INC-2026-0319-NAVIA_KR.md) |
| 03.19 | 마쓰다 (일본) | 아태·중동 | 낮음(추정) | 웹·API 직접 공략 | 패치 (추정) | [INC-2026-0319-MAZDA](INC-2026-0319-MAZDA_KR.md) |
| 03.19 | 호텔 닛코 프린세스 교토 (Expedia 관리자 계정, 일본) | 아태·중동 | 중간(추정) | 계정·키 사용 | 계정·키·세션 | [INC-2026-0319-HOTEL-NIKKO-KYOTO-EXPEDIA](INC-2026-0319-HOTEL-NIKKO-KYOTO-EXPEDIA_KR.md) |
| 03.18 | DarkSword iOS 익스플로잇 체인 (사우디·튀르키예·말레이시아·우크라이나) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-0318-DARKSWORD-IOS](INC-2026-0318-DARKSWORD-IOS_KR.md) |
| 03.18 | Cisco Secure FMC 제로데이 CVE-2026-20131 악용 Interlock 랜섬웨어 (여러 나라) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-0318-CISCO-FMC-INTERLOCK](INC-2026-0318-CISCO-FMC-INTERLOCK_KR.md) |
| 03.18 | Aura (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0318-AURA](INC-2026-0318-AURA_KR.md) |
| 03.17 | 메디카출판 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0317-MEDICA](INC-2026-0317-MEDICA_KR.md) |
| 03.16 | 영국 기업등록청 Companies House (영국) | 유럽 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0316-COMPANIES-HOUSE](INC-2026-0316-COMPANIES-HOUSE_KR.md) |
| 03.13 | 인튜이티브 서지컬 (다빈치 수술 로봇, 미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0313-INTUITIVE](INC-2026-0313-INTUITIVE_KR.md) |
| 03.12 | 바이킹 라인 (여객선사, 핀란드) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0312-VIKING-LINE](INC-2026-0312-VIKING-LINE_KR.md) |
| 03.12 | Telus Digital (캐나다) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0312-TELUS-DIGITAL](INC-2026-0312-TELUS-DIGITAL_KR.md) |
| 03.12 | Loblaw (캐나다 최대 식품·약국 유통사, 캐나다) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0312-LOBLAW](INC-2026-0312-LOBLAW_KR.md) |
| 03.11 | Stryker (미국) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0311-STRYKER](INC-2026-0311-STRYKER_KR.md) |
| 03.10 | 일본 스웨즈락 FST (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0310-SWAGELOK-JAPAN](INC-2026-0310-SWAGELOK-JAPAN_KR.md) |
| 03.10 | 스타벅스 직원 포털 Partner Central (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0310-STARBUCKS](INC-2026-0310-STARBUCKS_KR.md) |
| 03.10 | KDDI 웹커뮤니케이션즈 CPI (법인용 렌털 서버, 일본) | 아태·중동 | 낮음 | 웹·API 직접 공략 | 가용성 | [INC-2026-0310-KDDI-WEB-CPI-DDOS](INC-2026-0310-KDDI-WEB-CPI-DDOS_KR.md) |
| 03.09 | Signal·WhatsApp 계정 탈취 피싱 캠페인 (여러 나라) | 캠페인 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0309-SIGNAL-ACCOUNT-PHISHING](INC-2026-0309-SIGNAL-ACCOUNT-PHISHING_KR.md) |
| 03.09 | 에릭슨 미국 법인 (미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0309-ERICSSON-US](INC-2026-0309-ERICSSON-US_KR.md) |
| 03.06 | 무라타제작소 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0306-MURATA](INC-2026-0306-MURATA_KR.md) |
| 03.05 | 위키미디어 재단 Meta-Wiki (미국) | 북미 | 낮음(추정) | 계정·키 사용 (추정) | 배포 무결성 (추정) | [INC-2026-0305-WIKIMEDIA-META](INC-2026-0305-WIKIMEDIA-META_KR.md) |
| 03.04 | HungerRush (식당 주문·POS 플랫폼, 미국) | 북미 | 중간 | 협력사·클라우드 경유 | 계정·키·세션 | [INC-2026-0304-HUNGERRUSH](INC-2026-0304-HUNGERRUSH_KR.md) |
| 03.03 | LexisNexis Legal & Professional (미국) | 북미 | 낮음(추정) | 웹·API 직접 공략 (추정) | 패치 (추정) | [INC-2026-0303-LEXISNEXIS](INC-2026-0303-LEXISNEXIS_KR.md) |
| 03.03 | AkzoNobel 미국 사업장 (네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0303-AKZONOBEL](INC-2026-0303-AKZONOBEL_KR.md) |
| 02.27 | ManoMano (프랑스) | 유럽 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0227-MANOMANO](INC-2026-0227-MANOMANO_KR.md) |
| 02.24 | Wynn Resorts (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0224-WYNN-RESORTS](INC-2026-0224-WYNN-RESORTS_KR.md) |
| 02.24 | UFP Technologies (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0224-UFP-TECHNOLOGIES](INC-2026-0224-UFP-TECHNOLOGIES_KR.md) |
| 02.24 | 올랭피크 드 마르세유 (프랑스) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0224-OLYMPIQUE-MARSEILLE](INC-2026-0224-OLYMPIQUE-MARSEILLE_KR.md) |
| 02.24 | CarGurus (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0224-CARGURUS](INC-2026-0224-CARGURUS_KR.md) |
| 02.20 | FortiGate 600여 대 AI 활용 대량 침투 (55개국) | 캠페인 | 낮음 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0220-FORTIGATE-AI](INC-2026-0220-FORTIGATE-AI_KR.md) |
| 02.19 | 미시시피대학교 메디컬센터 UMMC (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0219-UMMC](INC-2026-0219-UMMC_KR.md) |
| 02.19 | 어드밴테스트 Advantest (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0219-ADVANTEST](INC-2026-0219-ADVANTEST_KR.md) |
| 02.18 | 프랑스 재정총국 FICOBA (프랑스) | 유럽 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0218-FICOBA](INC-2026-0218-FICOBA_KR.md) |
| 02.17 | 워싱턴호텔 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0217-WASHINGTON-HOTEL](INC-2026-0217-WASHINGTON-HOTEL_KR.md) |
| 02.17 | Dell RecoverPoint for VMs 제로데이 악용 UNC6201 (여러 나라) | 캠페인 | 높음 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0217-DELL-RECOVERPOINT](INC-2026-0217-DELL-RECOVERPOINT_KR.md) |
| 02.13 | 일본의과대학 무사시코스기병원 (일본) | 아태·중동 | 중간(추정) | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0213-NMS-MUSASHIKOSUGI](INC-2026-0213-NMS-MUSASHIKOSUGI_KR.md) |
| 02.13 | Figure Technology Solutions (미국) | 북미 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0213-FIGURE](INC-2026-0213-FIGURE_KR.md) |
| 02.13 | DavaIndia Pharmacy (인도) | 아태·중동 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0213-DAVAINDIA](INC-2026-0213-DAVAINDIA_KR.md) |
| 02.12 | Odido (네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0212-ODIDO](INC-2026-0212-ODIDO_KR.md) |
| 02.12 | BeyondTrust 원격지원 RCE 대량 악용 CVE-2026-1731 (여러 나라) | 캠페인 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-0212-BEYONDTRUST](INC-2026-0212-BEYONDTRUST_KR.md) |
| 02.11 | Outlook 추가 기능 AgreeTo 탈취 피싱 (여러 나라) | 캠페인 | 낮음 | 협력사·클라우드 경유 | 배포 무결성 | [INC-2026-0211-AGREETO-OUTLOOK-ADDIN](INC-2026-0211-AGREETO-OUTLOOK-ADDIN_KR.md) |
| 02.09 | SmarterTools (미국) | 북미 | 낮음 | 웹·API 직접 공략 | 패치 | [INC-2026-0209-SMARTERTOOLS](INC-2026-0209-SMARTERTOOLS_KR.md) |
| 02.09 | 싱가포르 통신 4사 Singtel·StarHub·M1·SIMBA (싱가포르) | 아태·중동 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-0209-SG-TELCOS-UNC3886](INC-2026-0209-SG-TELCOS-UNC3886_KR.md) |
| 02.06 | GEX(ジェックス) (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0206-GEX](INC-2026-0206-GEX_KR.md) |
| 02.06 | Flickr (미국) | 북미 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0206-FLICKR](INC-2026-0206-FLICKR_KR.md) |
| 02.06 | 유럽 정부기관 Ivanti EPMM 침해 (네덜란드·EU·핀란드) | 유럽 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-0206-EU-GOV-IVANTI-EPMM](INC-2026-0206-EU-GOV-IVANTI-EPMM_KR.md) |
| 02.06 | BridgePay Network Solutions (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0206-BRIDGEPAY](INC-2026-0206-BRIDGEPAY_KR.md) |
| 02.05 | Substack (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0205-SUBSTACK](INC-2026-0205-SUBSTACK_KR.md) |
| 02.04 | Conpet (루마니아) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0204-CONPET](INC-2026-0204-CONPET_KR.md) |
| 02.03 | 로마 사피엔차 대학교 (이탈리아) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0203-SAPIENZA](INC-2026-0203-SAPIENZA_KR.md) |
| 01.29 | Ivanti EPMM 제로데이 CVE-2026-1281·1340 (여러 나라) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-0129-IVANTI-EPMM](INC-2026-0129-IVANTI-EPMM_KR.md) |
| 01.26 | 아스마크 D style web (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0126-ASMARK-DSTYLE](INC-2026-0126-ASMARK-DSTYLE_KR.md) |
| 01.24 | 폴란드 재생에너지 발전소·열병합발전소 (폴란드) | 유럽 | 낮음(추정) | 웹·API 직접 공략 | 패치 | [INC-2026-0124-POLAND-ENERGY](INC-2026-0124-POLAND-ENERGY_KR.md) |
| 01.22 | 보이스피싱 연동 SSO 피싱 키트 캠페인 (여러 나라) | 캠페인 | 중간 | 계정·키 사용 | 계정·키·세션 | [INC-2026-0122-VISHING-SSO-KIT](INC-2026-0122-VISHING-SSO-KIT_KR.md) |
| 01.21 | Cisco Unified CM 제로데이 CVE-2026-20045 (여러 나라) | 캠페인 | 높음 | 웹·API 직접 공략 | 패치 | [INC-2026-0121-CISCO-UCM](INC-2026-0121-CISCO-UCM_KR.md) |
| 01.20 | UStrive (미국) | 북미 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0120-USTRIVE](INC-2026-0120-USTRIVE_KR.md) |
| 01.16 | 미네소타주 복지부 MnCHOICES (미국) | 북미 | 낮음 | 계정·키 사용 | 인증·인가 | [INC-2026-0116-MINNESOTA-DHS](INC-2026-0116-MINNESOTA-DHS_KR.md) |
| 01.15 | Grubhub (미국) | 북미 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0115-GRUBHUB](INC-2026-0115-GRUBHUB_KR.md) |
| 01.14 | 빅토리아주 교육부 (호주) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0114-VIC-EDUCATION](INC-2026-0114-VIC-EDUCATION_KR.md) |
| 01.14 | Bluspark Global (미국) | 북미 | 낮음 | 웹·API 직접 공략 | 인증·인가 | [INC-2026-0114-BLUSPARK](INC-2026-0114-BLUSPARK_KR.md) |
| 01.13 | AZ Monica 병원 (벨기에) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0113-AZ-MONICA](INC-2026-0113-AZ-MONICA_KR.md) |
| 01.12 | Target (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0112-TARGET](INC-2026-0112-TARGET_KR.md) |
| 01.12 | Endesa·Energía XXI (스페인) | 유럽 | 중간(추정) | 계정·키 사용 (추정) | 계정·키·세션 (추정) | [INC-2026-0112-ENDESA](INC-2026-0112-ENDESA_KR.md) |
| 01.12 | Betterment (미국) | 북미 | 중간 | 협력사·클라우드 경유 | 계정·키·세션 | [INC-2026-0112-BETTERMENT](INC-2026-0112-BETTERMENT_KR.md) |
| 01.10 | 유레일 Eurail B.V. (네덜란드) | 유럽 | 미상 | 미공개 | 미공개 | [INC-2026-0110-EURAIL](INC-2026-0110-EURAIL_KR.md) |
| 01.08 | 오키나와현립간호대학 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0108-OKINAWA-NURSING](INC-2026-0108-OKINAWA-NURSING_KR.md) |
| 01.08 | 케이우노(ケイ・ウノ) (일본) | 아태·중동 | 미상 | 웹·API 직접 공략 (추정) | 미공개 | [INC-2026-0108-KEI-UNO](INC-2026-0108-KEI-UNO_KR.md) |
| 01.07 | 도쿄도립대학 (일본) | 아태·중동 | 중간(추정) | 계정·키 사용 | 계정·키·세션 | [INC-2026-0107-TOKYO-METRO-UNIV](INC-2026-0107-TOKYO-METRO-UNIV_KR.md) |
| 01.07 | 고와에모리(興和江守) (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0107-KOWA-EMORI](INC-2026-0107-KOWA-EMORI_KR.md) |
| 01.06 | 미즈호리스 (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0106-MIZUHO-LEASING](INC-2026-0106-MIZUHO-LEASING_KR.md) |
| 01.06 | 칸바스(カンバス) (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0106-CANVASS](INC-2026-0106-CANVASS_KR.md) |
| 01.05 | Global-e 경유 Ledger 등 (이스라엘) | 아태·중동 | 중간 | 협력사·클라우드 경유 | 협력사·클라우드 접근 | [INC-2026-0105-GLOBAL-E-LEDGER](INC-2026-0105-GLOBAL-E-LEDGER_KR.md) |
| 01.05 | CAC Academic Support Navi (일본) | 아태·중동 | 미상 | 미공개 | 미공개 | [INC-2026-0105-CAC-ACADEMIC-SUPPORT-NAVI](INC-2026-0105-CAC-ACADEMIC-SUPPORT-NAVI_KR.md) |
| 01.02 | 먼로 대학교 Monroe University (미국) | 북미 | 미상 | 미공개 | 미공개 | [INC-2026-0102-MONROE-UNIV](INC-2026-0102-MONROE-UNIV_KR.md) |
| 01.02 | 일리노이주 복지부 IDHS (미국) | 북미 | 낮음 | 웹·API 직접 공략 | 자산·데이터 | [INC-2026-0102-ILLINOIS-DHS](INC-2026-0102-ILLINOIS-DHS_KR.md) |
