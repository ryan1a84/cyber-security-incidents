English: [README_EN.md](README_EN.md)

# 2026년 보안사고 기록 (건별)

보고서 "2026년 국내 보안사고 분석과 재발 방지 대책 (1~12월)"의 2장 표 382건과 5장·부록의 해외 사고 422건을 한 건씩 나눠 저장한 기록입니다.

- 국내 342건, 국내 게임사 16건, 해외 게임사 24건 (아래 목록)
- 해외 422건 목록은 [global/README.md](global/README.md)에 따로 있습니다. `index.json`에는 둘 다 들어 있고 `kind`로 구분합니다(국내 / 국내 게임 / 해외 게임사 / 해외).
- 표에 넣지 않은 건(공격자 주장, 해킹 아님, 원출처 미확인)과 그 이유는 [analysis/](analysis/)에 있습니다.
- 건수·비율 집계는 [STATS.md](STATS.md)에 있습니다. `index.json`에서 `scripts/make_stats.py`로 매일 다시 만듭니다.
- 라이선스: 기록·데이터는 CC BY 4.0, 스크립트는 MIT입니다. 가져다 쓸 때는 [출처를 꼭 표기](#라이선스와-출처-표기)해 주세요.
- 기준일: 2026-12-23 (공개일 기준, 최신순)

## 폴더 구성

| 위치 | 내용 |
|---|---|
| [Korea/](Korea/) | 국내·국내 게임사 사고 기록 (한·영) |
| [global/](global/README.md) | 해외 사고와 해외 게임사 사고 기록 (한·영) |
| [deep/](deep/) | 주요 건 심층 분석 |
| [analysis/](analysis/) | 표에 넣지 않은 건과 이유 |
| [scripts/](scripts/) | 집계 스크립트 |
| `index.json` | 전체 목록(기계 판독용), `file`에 기록 경로 |
| [STATS.md](STATS.md) | 건수·비율 집계 |

## 파일 규칙

- 파일명: `INC-2026-MMDD-대상_KR.md` (MMDD는 공개일). 국내·국내 게임사는 `Korea/`, 해외·해외 게임사는 `global/`에 둡니다.
- 참고 저장소의 `CTI-YYYY-MMDD-대상_언어.md` 방식을 따랐습니다.
- `index.json`: 같은 목록을 기계가 읽는 형식으로 담았습니다.

## 기록 한 건의 구성

1. 한 줄 요약: 피해 + 원인
2. 메타데이터 표: 발생일·공개일, 유형, 피해, 원인, 피해 규모, 공격 비용, 최초 침투 경로, 무너진 통제, ATT&CK 초기 침투, 근거 태그
3. 사건 개요: 보고서 3.8(일부는 3.1~3.7) 경위
4. 상세 분석: 보고서 3.1~3.7에 따로 다룬 건만
5. 공격 기법: 공개 자료에 나온 침투·확산·탈취 방법. 문장마다 근거 태그와 출처 링크. 드러나지 않았으면 "미공개"와 찾아본 곳
6. 재발 방지 점검 포인트: 이 사고에서 뚫린 지점을 막는 일, 더 일찍 잡는 일, 피해를 줄이는 일을 2~3줄로. 원인 미공개 건은 무너진 통제 기준 1~2줄. 추정 경로에 기댄 줄은 (추정 경로 기준) 표시. 심층 분석 건은 개발·운영·경영별 권고로 링크
7. 참고 자료: 보고서 10장 출처와 공격 기법 조사에서 찾은 자료

## 심층 분석 (deep/)

주요 건은 `deep/{사고 ID}_DEEP_KR.md`에 따로 분석했습니다. 해당 기록의 "공격 기법" 끝에 링크가 있습니다.

- 구성: 핵심 판단(확인/미확인 분리), 타임라인, 공격 기법과 ATT&CK 매핑, 행위자, 영향, 탐지·재발 방지 권고(개발·운영·경영), 게임사는 계정·재화·클라이언트·치트 관점 추가, 출처
- 선정 기준: 공격 비용 낮음 × 피해 큼 사고, 피해가 크거나 파급이 넓은 국내 게임사 사고 중 공개 자료가 충분한 건

## 분류 기준

- 공격 비용(심각도 대신 사용): 낮음 = 무인증 조회·무차별 대입·노출 키·미패치 / 중간 = 탈취 계정·세션, 위탁사·협력사·클라우드 경유 / 높음 = 제로데이·격리 우회 / 미상 = 경로 미공개. 경로가 일부만 공개되면 (추정).
- 최초 침투 경로(공격자 관점): 웹·API 직접 공략 / 계정·키 사용 / 협력사·클라우드 경유 / 미공개
- 무너진 통제(실무 관점): 인증·인가 / 협력사·클라우드 접근 / 계정·키·세션 / 패치 / 자산·데이터 / 배포 무결성 / 가용성 / 미공개
- ATT&CK 초기 침투: 경로에서 기계적으로 매핑(T1190·T1078·T1199). 모두 추정입니다.
- 근거 태그: [공식] 회사·기관 발표, [보도] 언론 보도, [주장] 공격자·제3자 주장(검증 안 됨), [추정] 이 기록의 판단
- 근거 수준과 피해 크기는 따로 표시합니다. 피해가 커도 근거가 [보도]뿐이면 그대로 둡니다.
- 공개일은 회사 공지·신고·첫 보도 중 가장 이른 날입니다. 2026-12-15에 5건을 바로잡아 사고 ID도 바뀌었습니다(현대카드 1206→1208, 인터넷우체국 1125→1127, 노란우산 1110→1114, 레진코믹스 1130→1203, SOOP 1206→1209). 2026-12-16에도 3건을 바로잡았습니다(한국전력 1122→1120, 행복ICT 1211→1207, 캐시워크 1101→1203: 발생일을 공개일로 적었던 것).

공격 비용 분포(국내·게임사, 추정 포함): 낮음 124, 중간 74, 높음 5, 미상 170
공격 기법: 공개 자료로 확인 217건, 미공개 156건

## 목록

| 공개일 | 대상 | 구분 | 공격 비용 | 최초 침투 경로 | 기록 | 심층 |
|---|---|---|---|---|---|---|
| 12.22 | 이케아코리아 (리뷰 위탁사 욧포) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1222-IKEA-KOREA-YOTPO](Korea/INC-2026-1222-IKEA-KOREA-YOTPO_KR.md) |  |
| 12.22 | 아디안 (한국 고객, 프랑스 본사 CRM) | 국내 | 미상 | 미공개 | [INC-2026-1222-ARDIAN-KOREA](Korea/INC-2026-1222-ARDIAN-KOREA_KR.md) |  |
| 12.22 | 리드앤톡 (영어교육 학습 프로그램) | 국내 | 미상 | 미공개 | [INC-2026-1222-READ-AND-TALK](Korea/INC-2026-1222-READ-AND-TALK_KR.md) |  |
| 12.22 | 한국로렉스 (스위스 본사 IT 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1222-ROLEX-KOREA](Korea/INC-2026-1222-ROLEX-KOREA_KR.md) |  |
| 12.22 | 나인뷰 (주식 교육 플랫폼 나주다·나주다 스쿨) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1222-NINEVIEW-NAJUDA](Korea/INC-2026-1222-NINEVIEW-NAJUDA_KR.md) |  |
| 12.22 | 메가존 (호스팅케이알 도메인 서비스) | 국내 | 미상 | 미공개 | [INC-2026-1222-MEGAZONE-HOSTINGKR](Korea/INC-2026-1222-MEGAZONE-HOSTINGKR_KR.md) |  |
| 12.21 | 에스큐아이소프트 (사내식당·카페 주문 결제 엘리가오더) | 국내 | 미상 | 미공개 | [INC-2026-1221-SQISOFT-ELIGAORDER](Korea/INC-2026-1221-SQISOFT-ELIGAORDER_KR.md) |  |
| 12.21 | 타이드스퀘어 (여행 플랫폼 투어비스) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1221-TOURVIS](Korea/INC-2026-1221-TOURVIS_KR.md) |  |
| 12.21 | 전북특별자치도 산하 출연기관 9곳 (공공기관 공통업무시스템 메신저 서버) | 국내 | 미상 | 미공개 | [INC-2026-1221-JEONBUK-AGENCIES-MESSENGER](Korea/INC-2026-1221-JEONBUK-AGENCIES-MESSENGER_KR.md) |  |
| 12.21 | 한경닷컴 (통합회원 관리 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1221-HANKYUNG-COM](Korea/INC-2026-1221-HANKYUNG-COM_KR.md) |  |
| 12.21 | 업스테이지 (업스테이지 콘솔) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1221-UPSTAGE-CONSOLE](Korea/INC-2026-1221-UPSTAGE-CONSOLE_KR.md) |  |
| 12.21 | 현대차증권 (모바일 홈페이지 비로그인 조회) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1221-HYUNDAI-CAR-SECURITIES](Korea/INC-2026-1221-HYUNDAI-CAR-SECURITIES_KR.md) |  |
| 12.20 | 준오뷰티 (준오헤어 공식 홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-1220-JUNO-HAIR](Korea/INC-2026-1220-JUNO-HAIR_KR.md) |  |
| 12.20 | 한국산업인력공단 (NCS·직무능력은행 홈페이지) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1220-HRDK-NCS](Korea/INC-2026-1220-HRDK-NCS_KR.md) |  |
| 12.20 | 한국수력원자력 (유자격공급자관리시스템 웹페이지) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1220-KHNP](Korea/INC-2026-1220-KHNP_KR.md) |  |
| 12.19 | 바바그라운드 (여행 플랫폼 노는법) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1219-NONEUNBEOP](Korea/INC-2026-1219-NONEUNBEOP_KR.md) |  |
| 12.19 | 서울대 텝스관리위원회 (TEPS 홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-1219-SNU-TEPS](Korea/INC-2026-1219-SNU-TEPS_KR.md) |  |
| 12.18 | 한국경제신문 (KED Global) | 국내 | 미상 | 미공개 | [INC-2026-1218-HANKYUNG-KED-GLOBAL](Korea/INC-2026-1218-HANKYUNG-KED-GLOBAL_KR.md) |  |
| 12.18 | 동성제약 | 국내 | 미상 | 미공개 | [INC-2026-1218-DONGSUNG-PHARM](Korea/INC-2026-1218-DONGSUNG-PHARM_KR.md) |  |
| 12.18 | 포스코이앤씨 (더샵 홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-1218-POSCO-ENC-THESHARP](Korea/INC-2026-1218-POSCO-ENC-THESHARP_KR.md) |  |
| 12.18 | 저축은행중앙회 (광고심의시스템) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1218-FSB-AD-REVIEW](Korea/INC-2026-1218-FSB-AD-REVIEW_KR.md) |  |
| 12.18 | 경희대학교 (포털·인포21) | 국내 | 미상 | 미공개 | [INC-2026-1218-KYUNGHEE-UNIV-INFO21](Korea/INC-2026-1218-KYUNGHEE-UNIV-INFO21_KR.md) |  |
| 12.18 | 모비릭스 | 국내 게임 | 낮음(추정) | 계정·키 사용 | [INC-2026-1218-MOBIRIX](Korea/INC-2026-1218-MOBIRIX_KR.md) |  |
| 12.18 | 웹젠 (뮤 모나크 운영관리 서버, 외부 수탁업체) | 국내 게임 | 중간 | 협력사·클라우드 경유 | [INC-2026-1218-WEBZEN-MU-MONARCH](Korea/INC-2026-1218-WEBZEN-MU-MONARCH_KR.md) |  |
| 12.18 | 한국수자원공사 (전자조달·인사·지방상수도 시스템) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1218-KWATER](Korea/INC-2026-1218-KWATER_KR.md) |  |
| 12.18 | 한컴위드 (홈페이지·미사용 이메일 백업 서버) | 국내 | 미상 | 미공개 | [INC-2026-1218-HANCOM-WITH](Korea/INC-2026-1218-HANCOM-WITH_KR.md) |  |
| 12.17 | KONAMI (공식 통판 코나미스타일, 일본) | 해외 게임사 | 미상 | 미공개 | [INC-2026-1217-KONAMI-STYLE](global/INC-2026-1217-KONAMI-STYLE_KR.md) |  |
| 12.17 | 이카이스 (외국어 학습 플랫폼 마이풀) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1217-MYPOOL](Korea/INC-2026-1217-MYPOOL_KR.md) |  |
| 12.17 | 팬박스 | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1217-FANBOX](Korea/INC-2026-1217-FANBOX_KR.md) |  |
| 12.17 | 님블바이츠 (슈퍼비) | 국내 게임 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1217-NIMBLEBITES-SUPERB](Korea/INC-2026-1217-NIMBLEBITES-SUPERB_KR.md) |  |
| 12.17 | 패스트뷰 (콘텐츠 유통 플랫폼 뷰어스) | 국내 | 미상 | 미공개 | [INC-2026-1217-FASTVIEW-VIEWUS](Korea/INC-2026-1217-FASTVIEW-VIEWUS_KR.md) |  |
| 12.17 | 매스프레소 (AI 학습 앱 콴다) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1217-MATHPRESSO-QANDA](Korea/INC-2026-1217-MATHPRESSO-QANDA_KR.md) |  |
| 12.17 | 티머니모빌리티 (PG 관리자웹) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1217-TMONEY-MOBILITY](Korea/INC-2026-1217-TMONEY-MOBILITY_KR.md) |  |
| 12.17 | SC제일은행 (인터넷뱅킹 부가서비스) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1217-SC-FIRST-BANK](Korea/INC-2026-1217-SC-FIRST-BANK_KR.md) |  |
| 12.17 | 우리은행 (제휴서비스 신청 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1217-WOORI-BANK](Korea/INC-2026-1217-WOORI-BANK_KR.md) |  |
| 12.17 | 교보문고 (학술논문 서비스 학회 홈페이지 위탁, 한국고고학회 등) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1217-KYOBO-SCHOLAR](Korea/INC-2026-1217-KYOBO-SCHOLAR_KR.md) |  |
| 12.16 | 디엘티파트너스 (커플 앱 비트윈) | 국내 | 미상 | 미공개 | [INC-2026-1216-BETWEEN](Korea/INC-2026-1216-BETWEEN_KR.md) |  |
| 12.16 | 자이닉스 (콘텐츠관리시스템, 장로회신학대 e강의실) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1216-XINICS-CMS](Korea/INC-2026-1216-XINICS-CMS_KR.md) |  |
| 12.16 | 겟스마트 (기업 교육 플랫폼 관리자 사이트) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1216-GETSMART](Korea/INC-2026-1216-GETSMART_KR.md) |  |
| 12.16 | 스마일게이트 | 국내 게임 | 미상 | 미공개 | [INC-2026-1216-SMILEGATE](Korea/INC-2026-1216-SMILEGATE_KR.md) |  |
| 12.15 | 스노우피크코리아 (일본 본사 멤버십 시스템 GMP) | 국내 | 미상 | 협력사·클라우드 경유 | [INC-2026-1215-SNOWPEAK-KOREA](Korea/INC-2026-1215-SNOWPEAK-KOREA_KR.md) |  |
| 12.15 | 아트박스 (온라인몰 품) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1215-ARTBOX-POOM](Korea/INC-2026-1215-ARTBOX-POOM_KR.md) |  |
| 12.15 | 농협몰 (NH싱씽몰) | 국내 | 미상 | 미공개 | [INC-2026-1215-NH-MALL](Korea/INC-2026-1215-NH-MALL_KR.md) |  |
| 12.14 | 법무부 (전자여행허가 K-ETA) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1214-MOJ-KETA](Korea/INC-2026-1214-MOJ-KETA_KR.md) |  |
| 12.14 | 힐리언스 선마을 (ERP 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1214-HEALIENCE](Korea/INC-2026-1214-HEALIENCE_KR.md) |  |
| 12.14 | 한미약품그룹 (한미약품·한미사이언스·온라인팜) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1214-HANMI-PHARM](Korea/INC-2026-1214-HANMI-PHARM_KR.md) |  |
| 12.14 | 본그룹 (본죽·본도시락) | 국내 | 미상 | 미공개 | [INC-2026-1214-BON-GROUP](Korea/INC-2026-1214-BON-GROUP_KR.md) |  |
| 12.14 | 신보·나우스넷·광안이앤씨 (특수관계사 3곳) | 국내 | 미상 | 미공개 | [INC-2026-1214-SHINBO-AFFILIATES](Korea/INC-2026-1214-SHINBO-AFFILIATES_KR.md) |  |
| 12.13 | 에임비랩 (사료관리 플랫폼 마이피드) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1213-AIMBLAB-MYFEED](Korea/INC-2026-1213-AIMBLAB-MYFEED_KR.md) |  |
| 12.13 | 언론중재위원회 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1213-PRESS-ARBITRATION](Korea/INC-2026-1213-PRESS-ARBITRATION_KR.md) |  |
| 12.13 | 나이스정보통신 (VAN사) | 국내 | 미상 | 미공개 | [INC-2026-1213-NICE-INFO](Korea/INC-2026-1213-NICE-INFO_KR.md) |  |
| 12.12 | 네슬레코리아 (본사 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1212-NESTLE-KOREA](Korea/INC-2026-1212-NESTLE-KOREA_KR.md) |  |
| 12.12 | 웅진씽크빅 (스마트올) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1212-WOONGJIN-THINKBIG](Korea/INC-2026-1212-WOONGJIN-THINKBIG_KR.md) |  |
| 12.12 | 풀무원 (샵풀무원) | 국내 | 미상 | 미공개 | [INC-2026-1212-PULMUONE](Korea/INC-2026-1212-PULMUONE_KR.md) |  |
| 12.12 | 인천국제공항보안 (더존비즈온 클라우드 ERP) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1212-IIAC-SECURITY](Korea/INC-2026-1212-IIAC-SECURITY_KR.md) |  |
| 12.12 | 에어프레미아 (믹스패널) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1212-AIR-PREMIA-MIXPANEL](Korea/INC-2026-1212-AIR-PREMIA-MIXPANEL_KR.md) |  |
| 12.11 | 삼성전자 (클라우드 업무 시스템) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1211-SAMSUNG-CLOUD](Korea/INC-2026-1211-SAMSUNG-CLOUD_KR.md) |  |
| 12.11 | 한국예탁결제원 | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1211-KSD](Korea/INC-2026-1211-KSD_KR.md) |  |
| 12.11 | 기아 (기아샵) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1211-KIA-SHOP](Korea/INC-2026-1211-KIA-SHOP_KR.md) |  |
| 12.11 | 제주도시가스 (정보시스템) | 국내 | 미상 | 미공개 | [INC-2026-1211-JEJU-CITYGAS](Korea/INC-2026-1211-JEJU-CITYGAS_KR.md) |  |
| 12.11 | 인크로스 (SKT 티딜 위탁) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1211-INCROSS](Korea/INC-2026-1211-INCROSS_KR.md) |  |
| 12.11 | 글로벌금융판매 (영업지원시스템 웹곰스) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1211-GLOBAL-FIN-SALES](Korea/INC-2026-1211-GLOBAL-FIN-SALES_KR.md) |  |
| 12.11 | 강남언니 (추가 유출) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1211-GANGNAM-UNNI](Korea/INC-2026-1211-GANGNAM-UNNI_KR.md) |  |
| 12.11 | Fenris Creations (EVE Online, 아이슬란드) | 해외 게임사 | 낮음 | 계정·키 사용 | [INC-2026-1211-FENRIS-EVE-ONLINE](global/INC-2026-1211-FENRIS-EVE-ONLINE_KR.md) |  |
| 12.11 | 전자금융업자·온투업자 40곳 | 국내 | 중간 | 계정·키 사용 | [INC-2026-1211-EFIN-P2P-40](Korea/INC-2026-1211-EFIN-P2P-40_KR.md) |  |
| 12.11 | BGF리테일 (CU 상담 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1211-BGF-CU-CS](Korea/INC-2026-1211-BGF-CU-CS_KR.md) |  |
| 12.10 | 보이저엑스 (손글씨 글꼴 서비스 온글잎) | 국내 | 미상 | 미공개 | [INC-2026-1210-VOYAGERX-OWNGLYPH](Korea/INC-2026-1210-VOYAGERX-OWNGLYPH_KR.md) |  |
| 12.10 | 숭실대학교 | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1210-SOONGSIL-UNIV](Korea/INC-2026-1210-SOONGSIL-UNIV_KR.md) |  |
| 12.10 | 법원행정처 (사법정보공개포털 판례 검색) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1210-SCOURT-PORTAL](Korea/INC-2026-1210-SCOURT-PORTAL_KR.md) |  |
| 12.10 | 삼성화재 (임직원 VDI) | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-1210-SAMSUNG-FIRE-VDI](Korea/INC-2026-1210-SAMSUNG-FIRE-VDI_KR.md) |  |
| 12.10 | 퀀티파이드이에스지 (ESG 보고서 작성 서비스) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1210-QESG](Korea/INC-2026-1210-QESG_KR.md) |  |
| 12.10 | 롯데온 | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1210-LOTTE-ON](Korea/INC-2026-1210-LOTTE-ON_KR.md) | [보기](deep/INC-2026-1210-LOTTE-ON_DEEP_KR.md) |
| 12.10 | 이수시스템 (채용 지원 솔루션) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1210-ISU-SYSTEM-RECRUIT](Korea/INC-2026-1210-ISU-SYSTEM-RECRUIT_KR.md) |  |
| 12.10 | 아이스크림미디어 (교육 플랫폼 아이스크림S) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1210-ICECREAM-MEDIA](Korea/INC-2026-1210-ICECREAM-MEDIA_KR.md) |  |
| 12.10 | Cygames (우마무스메 등 5종, 일본) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-1210-CYGAMES](global/INC-2026-1210-CYGAMES_KR.md) |  |
| 12.10 | 코웨이 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1210-COWAY](Korea/INC-2026-1210-COWAY_KR.md) |  |
| 12.10 | 서울과학기술대학교 (교직원용 통합정보시스템) | 국내 | 미상 | 미공개 | [INC-2026-1210-SEOULTECH](Korea/INC-2026-1210-SEOULTECH_KR.md) |  |
| 12.09 | 소노스테이션 (상조 서비스·아임레디몰) | 국내 | 미상 | 미공개 | [INC-2026-1209-SONO-STATION](Korea/INC-2026-1209-SONO-STATION_KR.md) |  |
| 12.09 | 웅진프리드라이프 (정보시스템) | 국내 | 미상 | 미공개 | [INC-2026-1209-WOONGJIN-PREEDLIFE](Korea/INC-2026-1209-WOONGJIN-PREEDLIFE_KR.md) |  |
| 12.09 | SOOP(숲토어) | 국내 게임 | 낮음 | 웹·API 직접 공략 | [INC-2026-1209-SOOP](Korea/INC-2026-1209-SOOP_KR.md) | [보기](deep/INC-2026-1209-SOOP_DEEP_KR.md) |
| 12.09 | 서울시 통합건강증진사업지원단 (홈페이지) | 국내 | 중간(추정) | 계정·키 사용 | [INC-2026-1209-SEOUL-HEALTH-SUPPORT](Korea/INC-2026-1209-SEOUL-HEALTH-SUPPORT_KR.md) |  |
| 12.09 | 링크 (LYNK POS 솔루션) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1209-LYNK-POS](Korea/INC-2026-1209-LYNK-POS_KR.md) |  |
| 12.09 | 극동대학교 (학생역량강화시스템) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1209-KDU-UNIV](Korea/INC-2026-1209-KDU-UNIV_KR.md) |  |
| 12.09 | 엠로 (엠로클라우드 운영 포털) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1209-EMRO-CLOUD](Korea/INC-2026-1209-EMRO-CLOUD_KR.md) |  |
| 12.08 | 투믹스 (내부 업무용 서비스) | 국내 | 미상 | 미공개 | [INC-2026-1208-TOOMICS-SRC](Korea/INC-2026-1208-TOOMICS-SRC_KR.md) |  |
| 12.08 | NHN페이코 (NHN클라우드) | 국내 | 높음(추정) | 협력사·클라우드 경유 | [INC-2026-1208-NHN-PAYCO](Korea/INC-2026-1208-NHN-PAYCO_KR.md) |  |
| 12.08 | 미트박스글로벌 (미트박스) | 국내 | 미상 | 미공개 | [INC-2026-1208-MEATBOX](Korea/INC-2026-1208-MEATBOX_KR.md) |  |
| 12.08 | 점포라인 (상가·점포 매매 플랫폼) | 국내 | 미상 | 미공개 | [INC-2026-1208-JUMPOLINE](Korea/INC-2026-1208-JUMPOLINE_KR.md) |  |
| 12.08 | 현대카드 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1208-HYUNDAI-CARD](Korea/INC-2026-1208-HYUNDAI-CARD_KR.md) | [보기](deep/INC-2026-1208-HYUNDAI-CARD_DEEP_KR.md) |
| 12.08 | 의료기관 136곳 | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1208-HOSPITALS-136](Korea/INC-2026-1208-HOSPITALS-136_KR.md) |  |
| 12.07 | LF (LF몰) | 국내 | 미상 | 미공개 | [INC-2026-1207-LF-MALL](Korea/INC-2026-1207-LF-MALL_KR.md) |  |
| 12.07 | 레고랜드 코리아 리조트 | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1207-LEGOLAND-KOREA](Korea/INC-2026-1207-LEGOLAND-KOREA_KR.md) |  |
| 12.07 | 한국과학영재학교 (학사 시스템·교내 메신저) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1207-KSA-ACADEMIC](Korea/INC-2026-1207-KSA-ACADEMIC_KR.md) |  |
| 12.07 | 해비치호텔앤드리조트 (업무 시스템) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1207-HAEVICHI](Korea/INC-2026-1207-HAEVICHI_KR.md) |  |
| 12.07 | 행복ICT (세종로컬푸드 위탁) | 국내 | 중간(추정) | 협력사·클라우드 경유 | [INC-2026-1207-HAENGBOK-ICT](Korea/INC-2026-1207-HAENGBOK-ICT_KR.md) |  |
| 12.07 | 대웅그룹 | 국내 | 미상 | 미공개 | [INC-2026-1207-DAEWOONG](Korea/INC-2026-1207-DAEWOONG_KR.md) |  |
| 12.07 | 부산시설공단 (공영주차장 구형 주차정보시스템) | 국내 | 미상 | 미공개 | [INC-2026-1207-BUSAN-BISCO-PARKING](Korea/INC-2026-1207-BUSAN-BISCO-PARKING_KR.md) |  |
| 12.06 | 공소청 (직원 복지 사이트) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1206-PROSECUTION-SERVICE](Korea/INC-2026-1206-PROSECUTION-SERVICE_KR.md) |  |
| 12.06 | LG에너지솔루션 | 국내 | 미상 | 협력사·클라우드 경유 (추정) | [INC-2026-1206-LG-ENERGY-SOLUTION](Korea/INC-2026-1206-LG-ENERGY-SOLUTION_KR.md) |  |
| 12.05 | KCC (거래처 주문 시스템 스마트파트너) | 국내 | 미상 | 미공개 | [INC-2026-1205-KCC-SMARTPARTNER](Korea/INC-2026-1205-KCC-SMARTPARTNER_KR.md) |  |
| 12.05 | 화순전남대학교병원 (내부 전산망) | 국내 | 미상 | 미공개 | [INC-2026-1205-HWASUN-CNUH](Korea/INC-2026-1205-HWASUN-CNUH_KR.md) |  |
| 12.05 | 프리텔레콤 (알뜰폰 프리티) | 국내 | 미상 | 미공개 | [INC-2026-1205-FREETELECOM](Korea/INC-2026-1205-FREETELECOM_KR.md) |  |
| 12.05 | 다날엔터테인먼트 (음원 유통 플랫폼 오로라) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1205-DANAL-AURORA](Korea/INC-2026-1205-DANAL-AURORA_KR.md) |  |
| 12.05 | 11번가 | 국내 | 미상 | 미공개 | [INC-2026-1205-11ST](Korea/INC-2026-1205-11ST_KR.md) |  |
| 12.04 | 다인 (심리상담 플랫폼 트로스트) | 국내 | 미상 | 미공개 | [INC-2026-1204-TROST](Korea/INC-2026-1204-TROST_KR.md) |  |
| 12.04 | 투믹스 (웹툰 서비스) | 국내 | 미상 | 미공개 | [INC-2026-1204-TOOMICS-OUTAGE](Korea/INC-2026-1204-TOOMICS-OUTAGE_KR.md) |  |
| 12.04 | 계단뿌셔클럽 (이동약자 접근성 정보 앱) | 국내 | 미상 | 미공개 | [INC-2026-1204-STAIRCRUSHER-CLUB](Korea/INC-2026-1204-STAIRCRUSHER-CLUB_KR.md) |  |
| 12.04 | 평강제일교회 (교적·헌금 시스템 위탁업체) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1204-PYEONGGANG-VENDOR](Korea/INC-2026-1204-PYEONGGANG-VENDOR_KR.md) |  |
| 12.04 | 옴니커넥트 (마인드게이즈 심리측정 플랫폼) | 국내 | 미상 | 미공개 | [INC-2026-1204-OMNICONNECT](Korea/INC-2026-1204-OMNICONNECT_KR.md) |  |
| 12.04 | 나노기술연구협의회 (홈페이지) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1204-NANO-TECH-COUNCIL](Korea/INC-2026-1204-NANO-TECH-COUNCIL_KR.md) |  |
| 12.04 | 머니박스레밋 (소액해외송금) | 국내 | 미상 | 미공개 | [INC-2026-1204-MONEYBOX-REMIT](Korea/INC-2026-1204-MONEYBOX-REMIT_KR.md) |  |
| 12.04 | 절세로봇 (세무관리 서비스 운영 서버) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1204-JEOLSE-ROBOT](Korea/INC-2026-1204-JEOLSE-ROBOT_KR.md) |  |
| 12.04 | 효성에프엠에스 (자동이체·전자결제 시스템) | 국내 | 낮음 | 계정·키 사용 | [INC-2026-1204-HYOSUNG-FMS](Korea/INC-2026-1204-HYOSUNG-FMS_KR.md) |  |
| 12.04 | 그레이트북스 | 국내 | 미상 | 미공개 | [INC-2026-1204-GREATBOOKS](Korea/INC-2026-1204-GREATBOOKS_KR.md) |  |
| 12.04 | 부산디자인진흥원 (아시아디자인플랫폼) | 국내 | 미상 | 미공개 | [INC-2026-1204-BUSAN-DESIGN](Korea/INC-2026-1204-BUSAN-DESIGN_KR.md) |  |
| 12.03 | 사이먼글로벌보험중개 (단체상해보험 앱) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1203-SIMON-GLOBAL-INS](Korea/INC-2026-1203-SIMON-GLOBAL-INS_KR.md) |  |
| 12.03 | 솔트웨어 (핏클라우드) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1203-SALTWARE](Korea/INC-2026-1203-SALTWARE_KR.md) |  |
| 12.03 | 레진코믹스 | 국내 | 낮음(추정) | 미공개 | [INC-2026-1203-LEZHIN](Korea/INC-2026-1203-LEZHIN_KR.md) | [보기](deep/INC-2026-1203-LEZHIN_DEEP_KR.md) |
| 12.03 | 한국산업은행 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1203-KDB](Korea/INC-2026-1203-KDB_KR.md) |  |
| 12.03 | 중앙청과 (업무시스템·홈페이지 회원) | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-1203-JOONGANG-CHUNGGWA](Korea/INC-2026-1203-JOONGANG-CHUNGGWA_KR.md) |  |
| 12.03 | 골프존카운티 (골프장 예약 서버) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1203-GOLFZON-COUNTY](Korea/INC-2026-1203-GOLFZON-COUNTY_KR.md) |  |
| 12.03 | 캐시워크 | 국내 | 낮음 | 계정·키 사용 | [INC-2026-1203-CASHWALK](Korea/INC-2026-1203-CASHWALK_KR.md) |  |
| 12.03 | 아발론교육 (홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-1203-AVALON-EDU](Korea/INC-2026-1203-AVALON-EDU_KR.md) |  |
| 12.03 | 에어스메디컬 | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-1203-AIRS-MEDICAL](Korea/INC-2026-1203-AIRS-MEDICAL_KR.md) |  |
| 12.02 | 티오더 | 국내 | 미상 | 미공개 | [INC-2026-1202-TORDER](Korea/INC-2026-1202-TORDER_KR.md) |  |
| 12.02 | 스펙트라 (기업용 상담 솔루션·구독 서비스) | 국내 | 미상 | 미공개 | [INC-2026-1202-SPECTRA](Korea/INC-2026-1202-SPECTRA_KR.md) |  |
| 12.02 | 옵스나우 (클라우드 비용관리 플랫폼) | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-1202-OPSNOW](Korea/INC-2026-1202-OPSNOW_KR.md) |  |
| 12.02 | 계명대학교 (학사모바일 서버) | 국내 | 미상 | 미공개 | [INC-2026-1202-KEIMYUNG-UNIV](Korea/INC-2026-1202-KEIMYUNG-UNIV_KR.md) |  |
| 12.02 | 바른컴퍼니 (레터비콤마 모바일 청첩장) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1202-BARUNSON-LETTERB](Korea/INC-2026-1202-BARUNSON-LETTERB_KR.md) |  |
| 12.01 | 퍼블로그 (사진 인화·포토북 서비스) | 국내 | 미상 | 미공개 | [INC-2026-1201-PUBLOG](Korea/INC-2026-1201-PUBLOG_KR.md) |  |
| 12.01 | 페이소프트 (정기결제·후원관리 서비스) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1201-PAYSOFT](Korea/INC-2026-1201-PAYSOFT_KR.md) |  |
| 12.01 | NH투자증권 | 국내 | 미상 | 미공개 | [INC-2026-1201-NH-INVEST-SEC](Korea/INC-2026-1201-NH-INVEST-SEC_KR.md) |  |
| 12.01 | NC다이노스 | 국내 게임 | 낮음 | 계정·키 사용 | [INC-2026-1201-NC-DINOS](Korea/INC-2026-1201-NC-DINOS_KR.md) |  |
| 12.01 | 카카오브이엑스 (브이엑스몰) | 국내 | 미상 | 미공개 | [INC-2026-1201-KAKAOVX-VXMALL](Korea/INC-2026-1201-KAKAOVX-VXMALL_KR.md) |  |
| 12.01 | 한화생명 (다이렉트 홈페이지) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1201-HANWHA-LIFE](Korea/INC-2026-1201-HANWHA-LIFE_KR.md) |  |
| 12.01 | 링크허브 (소개팅 앱 아만다) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1201-AMANDA](Korea/INC-2026-1201-AMANDA_KR.md) |  |
| 11.30 | 상상인플러스저축은행 (모바일 전자결재시스템) | 국내 | 미상 | 미공개 | [INC-2026-1130-SANGSANGIN-PLUS-SB](Korea/INC-2026-1130-SANGSANGIN-PLUS-SB_KR.md) |  |
| 11.30 | 민병철교육그룹 (전화·화상영어 민병철유폰) | 국내 | 미상 | 미공개 | [INC-2026-1130-UPHONE](Korea/INC-2026-1130-UPHONE_KR.md) |  |
| 11.30 | KT스카이라이프 | 국내 | 미상 | 미공개 | [INC-2026-1130-KT-SKYLIFE](Korea/INC-2026-1130-KT-SKYLIFE_KR.md) |  |
| 11.30 | 금융투자협회 (회원사 업무관리시스템) | 국내 | 미상 | 미공개 | [INC-2026-1130-KOFIA](Korea/INC-2026-1130-KOFIA_KR.md) |  |
| 11.30 | 제주은행 | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1130-JEJU-BANK](Korea/INC-2026-1130-JEJU-BANK_KR.md) |  |
| 11.30 | 에프앤가이드 (WiseReport·QuantiWise 등 웹서비스) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1130-FNGUIDE](Korea/INC-2026-1130-FNGUIDE_KR.md) |  |
| 11.29 | 나눔과나눔 | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1129-NANUM](Korea/INC-2026-1129-NANUM_KR.md) |  |
| 11.29 | 보람상조리더스 (업무시스템) | 국내 | 미상 | 미공개 | [INC-2026-1129-BORAM-LEADERS](Korea/INC-2026-1129-BORAM-LEADERS_KR.md) |  |
| 11.28 | 순창군 (군립도서관 도서관리시스템) | 국내 | 미상 | 미공개 | [INC-2026-1128-SUNCHANG-LIBRARY](Korea/INC-2026-1128-SUNCHANG-LIBRARY_KR.md) |  |
| 11.28 | 평강제일교회 (교인 정보·말씀자료실 서버) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1128-PYEONGGANG-CHURCH](Korea/INC-2026-1128-PYEONGGANG-CHURCH_KR.md) |  |
| 11.28 | 나오나우 (어린이 화상영어 운영시스템) | 국내 | 미상 | 미공개 | [INC-2026-1128-NAONOW](Korea/INC-2026-1128-NAONOW_KR.md) |  |
| 11.28 | 엠피솔루션스 (망고페이 결제청구 서비스) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1128-MANGOPAY](Korea/INC-2026-1128-MANGOPAY_KR.md) |  |
| 11.28 | Jagex (룬스케이프, 영국) | 해외 게임사 | 미상 | 미공개 | [INC-2026-1128-JAGEX](global/INC-2026-1128-JAGEX_KR.md) |  |
| 11.28 | 이나인페이 (소액해외송금·결제대행) | 국내 | 미상 | 미공개 | [INC-2026-1128-E9PAY](Korea/INC-2026-1128-E9PAY_KR.md) |  |
| 11.28 | 다보스병원 (홈페이지·임직원용 전산서버) | 국내 | 미상 | 미공개 | [INC-2026-1128-DAVOS-HOSPITAL](Korea/INC-2026-1128-DAVOS-HOSPITAL_KR.md) |  |
| 11.27 | 이브로드캐스팅 (삼프로TV 앱, 2차) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1127-SAMPRO-TV-2](Korea/INC-2026-1127-SAMPRO-TV-2_KR.md) |  |
| 11.27 | NHN와플랫 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1127-NHN-WAPLAT](Korea/INC-2026-1127-NHN-WAPLAT_KR.md) |  |
| 11.27 | 민다 (한인민박·투어 예약 플랫폼) | 국내 | 미상 | 미공개 | [INC-2026-1127-MINDA](Korea/INC-2026-1127-MINDA_KR.md) |  |
| 11.27 | 한국거래소 (KIND) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1127-KRX-KIND](Korea/INC-2026-1127-KRX-KIND_KR.md) |  |
| 11.27 | 한국도서관협회 (홈페이지 회원) | 국내 | 미상 | 미공개 | [INC-2026-1127-KOREA-LIB-ASSOC](Korea/INC-2026-1127-KOREA-LIB-ASSOC_KR.md) |  |
| 11.27 | 전북은행 | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1127-JB-BANK](Korea/INC-2026-1127-JB-BANK_KR.md) |  |
| 11.27 | 굿닥 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1127-GOODOC](Korea/INC-2026-1127-GOODOC_KR.md) |  |
| 11.27 | 우정사업본부 (인터넷우체국) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1127-EPOST](Korea/INC-2026-1127-EPOST_KR.md) | [보기](deep/INC-2026-1127-EPOST_DEEP_KR.md) |
| 11.26 | 뒤끝 (게임 서버 BaaS) | 국내 게임 | 낮음 | 웹·API 직접 공략 | [INC-2026-1126-THEBACKEND](Korea/INC-2026-1126-THEBACKEND_KR.md) |  |
| 11.26 | Sh수협은행 (홈페이지 본인정보 조회 서비스) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1126-SUHYUP-BANK](Korea/INC-2026-1126-SUHYUP-BANK_KR.md) |  |
| 11.26 | CJ올리브영 | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-1126-OLIVE-YOUNG](Korea/INC-2026-1126-OLIVE-YOUNG_KR.md) |  |
| 11.26 | 호텔스토리 (숙박 예약관리·부킹엔진) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1126-HOTELSTORY-2ND](Korea/INC-2026-1126-HOTELSTORY-2ND_KR.md) |  |
| 11.26 | 고고밴코리아 (기업 물류 플랫폼 고고엑스) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1126-GOGOX](Korea/INC-2026-1126-GOGOX_KR.md) |  |
| 11.26 | 동아대학교 (도서관 전자책 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1126-DONGA-UNIV-EBOOK](Korea/INC-2026-1126-DONGA-UNIV-EBOOK_KR.md) |  |
| 11.26 | 커넥트웨이브 (다나와) | 국내 | 미상 | 미공개 | [INC-2026-1126-DANAWA](Korea/INC-2026-1126-DANAWA_KR.md) |  |
| 11.26 | 사이버스텝 (토레바, 일본) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-1126-CYBERSTEP-TOREBA](global/INC-2026-1126-CYBERSTEP-TOREBA_KR.md) |  |
| 11.26 | 에이시스 (Ci-en, 일본) | 해외 게임사 | 낮음 | 웹·API 직접 공략 | [INC-2026-1126-ASYS-CIEN](global/INC-2026-1126-ASYS-CIEN_KR.md) |  |
| 11.25 | 공간정보산업진흥원 (홈페이지 교육신청·컨설팅 접수) | 국내 | 미상 | 미공개 | [INC-2026-1125-SPATIAL-INFO-AGENCY](Korea/INC-2026-1125-SPATIAL-INFO-AGENCY_KR.md) |  |
| 11.25 | 소프톤엔터테인먼트 (다크에덴) | 국내 게임 | 낮음 | 웹·API 직접 공략 | [INC-2026-1125-SOFTON-DARKEDEN](Korea/INC-2026-1125-SOFTON-DARKEDEN_KR.md) |  |
| 11.25 | 팸텍 (업무시스템 서버) | 국내 | 미상 | 미공개 | [INC-2026-1125-PAMTEK](Korea/INC-2026-1125-PAMTEK_KR.md) |  |
| 11.25 | 한국생산성본부 (에듀테크센터 온라인 교육사이트) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1125-KPC-EDUTECH](Korea/INC-2026-1125-KPC-EDUTECH_KR.md) |  |
| 11.25 | DHL코리아 (본사 교육관리 시스템 CIS 포털) | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-1125-DHL-KOREA-CIS](Korea/INC-2026-1125-DHL-KOREA-CIS_KR.md) |  |
| 11.24 | 토큰포스트 (가상자산 전문매체 홈페이지) | 국내 | 중간(추정) | 계정·키 사용 | [INC-2026-1124-TOKENPOST](Korea/INC-2026-1124-TOKENPOST_KR.md) |  |
| 11.24 | 국립순천대학교 (구 향림통시스템) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1124-SUNCHON-UNIV](Korea/INC-2026-1124-SUNCHON-UNIV_KR.md) |  |
| 11.24 | NHN KCP | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1124-NHN-KCP](Korea/INC-2026-1124-NHN-KCP_KR.md) |  |
| 11.24 | 한국투자저축은행 (모바일 홈페이지) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1124-KOREAINV-SAVINGS](Korea/INC-2026-1124-KOREAINV-SAVINGS_KR.md) |  |
| 11.24 | 이머니 (주식 정보 서비스 엑스원) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1124-EMONEY-XONE](Korea/INC-2026-1124-EMONEY-XONE_KR.md) |  |
| 11.23 | 한국정보통신 (KICC) | 국내 | 미상 | 미공개 | [INC-2026-1123-KICC](Korea/INC-2026-1123-KICC_KR.md) |  |
| 11.23 | 서울시교육청 정독도서관 (홈페이지 이용자 만족도 설문) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1123-JEONGDOK-LIBRARY](Korea/INC-2026-1123-JEONGDOK-LIBRARY_KR.md) |  |
| 11.23 | HD현대로보틱스 (공식 홈페이지 회원) | 국내 | 미상 | 미공개 | [INC-2026-1123-HD-HYUNDAI-ROBOTICS](Korea/INC-2026-1123-HD-HYUNDAI-ROBOTICS_KR.md) |  |
| 11.22 | 한칸 (행사장비 렌탈 플랫폼) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1122-HANKAN](Korea/INC-2026-1122-HANKAN_KR.md) |  |
| 11.21 | 윙크컴퍼니 (렌즈 앱 윙크·하파크리스틴 홈페이지) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1121-WINK-COMPANY](Korea/INC-2026-1121-WINK-COMPANY_KR.md) |  |
| 11.21 | 삼성증권 | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1121-SAMSUNG-SECURITIES](Korea/INC-2026-1121-SAMSUNG-SECURITIES_KR.md) |  |
| 11.21 | KIS정보통신 | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1121-KIS-INFO](Korea/INC-2026-1121-KIS-INFO_KR.md) |  |
| 11.20 | 웰컴페이먼츠 (PG 가맹점 관리자 페이지) | 국내 | 미상 | 미공개 | [INC-2026-1120-WELCOME-PAYMENTS](Korea/INC-2026-1120-WELCOME-PAYMENTS_KR.md) |  |
| 11.20 | 컬리 (업무 시스템, 컬리 큐레이터) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1120-KURLY](Korea/INC-2026-1120-KURLY_KR.md) |  |
| 11.20 | 한국전력 | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1120-KEPCO](Korea/INC-2026-1120-KEPCO_KR.md) |  |
| 11.20 | 블랙다이아몬드 코리아 (외주 주문·출고 ERP) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1120-BLACKDIAMOND-KR](Korea/INC-2026-1120-BLACKDIAMOND-KR_KR.md) |  |
| 11.20 | 에이엠씨손해보험중개 (보험금 청구 앱 AMC air) | 국내 | 미상 | 미공개 | [INC-2026-1120-AMC-INSURANCE](Korea/INC-2026-1120-AMC-INSURANCE_KR.md) |  |
| 11.19 | 포항공과대학교 (연구장비지원포털·IT서비스포털·대학통합포털) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1119-POSTECH](Korea/INC-2026-1119-POSTECH_KR.md) |  |
| 11.19 | 하나저축은행 (모바일 웹 고객확인 재이행 시스템) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1119-HANA-SAVINGS](Korea/INC-2026-1119-HANA-SAVINGS_KR.md) |  |
| 11.19 | 케어링 (내부 데이터 조회 도구) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1119-CARING](Korea/INC-2026-1119-CARING_KR.md) |  |
| 11.18 | 과학기술인공제회 | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1118-SEMA](Korea/INC-2026-1118-SEMA_KR.md) |  |
| 11.18 | 배재대학교 (LMS·학사·그룹웨어) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1118-PAICHAI-UNIV](Korea/INC-2026-1118-PAICHAI-UNIV_KR.md) |  |
| 11.18 | KG에듀원 (저축은행 교육관리 사이트) | 국내 | 미상 | 미공개 | [INC-2026-1118-KG-EDUONE](Korea/INC-2026-1118-KG-EDUONE_KR.md) |  |
| 11.18 | 전주대학교 (온라인 교양교육 서비스 AHA) | 국내 | 미상 | 미공개 | [INC-2026-1118-JEONJU-UNIV](Korea/INC-2026-1118-JEONJU-UNIV_KR.md) |  |
| 11.18 | 전북특별자치도교육청 (통학차량 관리시스템) | 국내 | 미상 | 미공개 | [INC-2026-1118-JBE-SCHOOLBUS](Korea/INC-2026-1118-JBE-SCHOOLBUS_KR.md) |  |
| 11.18 | CJ대한통운 (오네 챗봇) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1118-CJ-LOGISTICS-ONE](Korea/INC-2026-1118-CJ-LOGISTICS-ONE_KR.md) |  |
| 11.17 | 영남대학교 (도서관 ebook·취업 홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-1117-YEUNGNAM-UNIV](Korea/INC-2026-1117-YEUNGNAM-UNIV_KR.md) |  |
| 11.17 | 메타엠 (상담 위탁사) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1117-METAM](Korea/INC-2026-1117-METAM_KR.md) |  |
| 11.17 | 다우기술 (다우오피스) | 국내 | 미상 | 미공개 | [INC-2026-1117-DAOU-OFFICE](Korea/INC-2026-1117-DAOU-OFFICE_KR.md) |  |
| 11.16 | 예별손해보험 (엘케이보험중개 단체보험 청구 시스템) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1116-YEBYEOL-INS](Korea/INC-2026-1116-YEBYEOL-INS_KR.md) |  |
| 11.16 | 업스테어스 (중고폰 매입·재고관리 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1116-UPSTAIRS](Korea/INC-2026-1116-UPSTAIRS_KR.md) |  |
| 11.16 | 서울시립대학교 (홈페이지) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1116-UOS-HOMEPAGE](Korea/INC-2026-1116-UOS-HOMEPAGE_KR.md) |  |
| 11.16 | 행정안전부 (행정기관 업무용 이메일 시스템) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1116-MOIS-WORKMAIL](Korea/INC-2026-1116-MOIS-WORKMAIL_KR.md) |  |
| 11.16 | 한성대학교 (종합정보시스템·웹메일) | 국내 | 미상 | 미공개 | [INC-2026-1116-HANSUNG-UNIV](Korea/INC-2026-1116-HANSUNG-UNIV_KR.md) |  |
| 11.16 | 엔터인 (데모 웹사이트) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1116-ENTERIN](Korea/INC-2026-1116-ENTERIN_KR.md) |  |
| 11.16 | 동서울대학교 (대학 포털서비스) | 국내 | 미상 | 미공개 | [INC-2026-1116-DONGSEOUL-UNIV](Korea/INC-2026-1116-DONGSEOUL-UNIV_KR.md) |  |
| 11.15 | 두꺼비세상 (부동산 직거래 플랫폼 피터팬의 좋은방 구하기) | 국내 | 미상 | 미공개 | [INC-2026-1115-PETERPAN](Korea/INC-2026-1115-PETERPAN_KR.md) |  |
| 11.15 | 모두의잡스 (홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-1115-MODOOJOBS](Korea/INC-2026-1115-MODOOJOBS_KR.md) |  |
| 11.14 | 대학 28\~30곳 (rERP) | 국내 | 중간 | 웹·API 직접 공략 | [INC-2026-1114-UNIV-RERP](Korea/INC-2026-1114-UNIV-RERP_KR.md) |  |
| 11.14 | 서브원 (경영지원 시스템) | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-1114-SERVEONE](Korea/INC-2026-1114-SERVEONE_KR.md) |  |
| 11.14 | 삼성전자 (북미 광고 벤더) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1114-SAMSUNG-US-ADVENDOR](Korea/INC-2026-1114-SAMSUNG-US-ADVENDOR_KR.md) |  |
| 11.14 | 한국조폐공사 (모바일 지역사랑상품권 '착') | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1114-KOMSCO-CHAK](Korea/INC-2026-1114-KOMSCO-CHAK_KR.md) |  |
| 11.14 | 한국발명진흥회 (아이디어로 플랫폼) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1114-KIPA-IDEARO](Korea/INC-2026-1114-KIPA-IDEARO_KR.md) |  |
| 11.14 | 중소기업중앙회 (노란우산) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1114-KBIZ-NORANUSAN](Korea/INC-2026-1114-KBIZ-NORANUSAN_KR.md) | [보기](deep/INC-2026-1114-KBIZ-NORANUSAN_DEEP_KR.md) |
| 11.13 | 넥스페이스 (메이플스토리 유니버스 오프체인 서버) | 국내 게임 | 미상 | 미공개 | [INC-2026-1113-MAPLESTORY-UNIV](Korea/INC-2026-1113-MAPLESTORY-UNIV_KR.md) |  |
| 11.13 | 리브애니웨어 (한달살기·단기임대 예약 플랫폼) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1113-LIVEANYWHERE](Korea/INC-2026-1113-LIVEANYWHERE_KR.md) |  |
| 11.13 | 경일대학교 (교직원 전자문서시스템) | 국내 | 미상 | 미공개 | [INC-2026-1113-KYUNGIL-UNIV](Korea/INC-2026-1113-KYUNGIL-UNIV_KR.md) |  |
| 11.13 | KB캐피탈 (자동차 임대자산관리시스템) | 국내 | 미상 | 미공개 | [INC-2026-1113-KB-CAPITAL](Korea/INC-2026-1113-KB-CAPITAL_KR.md) |  |
| 11.13 | 디케이테크인 (카카오워크) | 국내 | 미상 | 미공개 | [INC-2026-1113-KAKAOWORK](Korea/INC-2026-1113-KAKAOWORK_KR.md) |  |
| 11.13 | 인제대학교 (수업 운영 사이트 서버) | 국내 | 미상 | 미공개 | [INC-2026-1113-INJE-UNIV](Korea/INC-2026-1113-INJE-UNIV_KR.md) |  |
| 11.13 | 아미쿠스렉스 (로폼) | 국내 | 미상 | 미공개 | [INC-2026-1113-AMICUSLEX-LAWFORM](Korea/INC-2026-1113-AMICUSLEX-LAWFORM_KR.md) |  |
| 11.12 | NHN두레이 | 국내 | 낮음 | 계정·키 사용 | [INC-2026-1112-NHN-DOORAY](Korea/INC-2026-1112-NHN-DOORAY_KR.md) |  |
| 11.12 | 뉴젬스튜디오 (TBH: 태스크바 히어로) | 국내 게임 | 중간 | 협력사·클라우드 경유 | [INC-2026-1112-NEWGEMS-TBH](Korea/INC-2026-1112-NEWGEMS-TBH_KR.md) | [보기](deep/INC-2026-1112-NEWGEMS-TBH_DEEP_KR.md) |
| 11.12 | 전남광주통합특별시 동구 (우리동네 do반장 앱) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1112-DONGGU-DOBANJANG](Korea/INC-2026-1112-DONGGU-DOBANJANG_KR.md) |  |
| 11.11 | 멀티캠퍼스 (러닝플랫폼) | 국내 | 미상 | 미공개 | [INC-2026-1111-MULTICAMPUS](Korea/INC-2026-1111-MULTICAMPUS_KR.md) |  |
| 11.10 | 쏘카 | 국내 | 중간 | 계정·키 사용 | [INC-2026-1110-SOCAR](Korea/INC-2026-1110-SOCAR_KR.md) |  |
| 11.10 | 한일네트웍스 (유베이스 그룹 IT 인프라 자회사) | 국내 | 미상 | 미공개 | [INC-2026-1110-HANIL-NETWORKS](Korea/INC-2026-1110-HANIL-NETWORKS_KR.md) |  |
| 11.09 | 트래볼루션 (뱅크오브트립·서울패스 예약 관리 시스템) | 국내 | 미상 | 미공개 | [INC-2026-1109-TRAVOLUTION](Korea/INC-2026-1109-TRAVOLUTION_KR.md) |  |
| 11.09 | 세가·세가 페이브 (일본) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-1109-SEGA-ARARA](global/INC-2026-1109-SEGA-ARARA_KR.md) |  |
| 11.09 | 경기신용보증재단 (누리집 상담예약시스템) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1109-GGSINBO](Korea/INC-2026-1109-GGSINBO_KR.md) |  |
| 11.09 | 금융보안원 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1109-FSI](Korea/INC-2026-1109-FSI_KR.md) |  |
| 11.09 | 부산외국어대학교 (평생교육원 업무용 PC) | 국내 | 미상 | 미공개 | [INC-2026-1109-BUFS](Korea/INC-2026-1109-BUFS_KR.md) |  |
| 11.08 | SM엔터테인먼트 (전자결재 등 업무시스템, 계열사 포함) | 국내 | 미상 | 미공개 | [INC-2026-1108-SM-ENT](Korea/INC-2026-1108-SM-ENT_KR.md) |  |
| 11.08 | 섹타나인 (지급대행서비스) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1108-SECTANINE](Korea/INC-2026-1108-SECTANINE_KR.md) |  |
| 11.07 | 시그널토크 (Maru-Jan, 일본) | 해외 게임사 | 낮음 | 웹·API 직접 공략 | [INC-2026-1107-SIGNALTALK](global/INC-2026-1107-SIGNALTALK_KR.md) |  |
| 11.07 | 미래에셋증권 | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1107-MIRAE-SECURITIES](Korea/INC-2026-1107-MIRAE-SECURITIES_KR.md) |  |
| 11.07 | DHL코리아 (본사 임직원 만족도 조사 위탁업체) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1107-DHL-KOREA-EOS](Korea/INC-2026-1107-DHL-KOREA-EOS_KR.md) |  |
| 11.06 | 줌줌투어 (여행 예약 플랫폼) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1106-ZOOMZOOMTOUR](Korea/INC-2026-1106-ZOOMZOOMTOUR_KR.md) |  |
| 11.06 | 더블엔씨 (기프티콘 거래 플랫폼 니콘내콘) | 국내 | 미상 | 미공개 | [INC-2026-1106-NICONNICON](Korea/INC-2026-1106-NICONNICON_KR.md) |  |
| 11.06 | 하이퍼리즘 (업무용 서버·클라우드 저장소) | 국내 | 미상 | 미공개 | [INC-2026-1106-HYPERITHM](Korea/INC-2026-1106-HYPERITHM_KR.md) |  |
| 11.06 | 두꺼비세상 (아파트 생활 플랫폼 아파트너) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1106-APARTNER](Korea/INC-2026-1106-APARTNER_KR.md) |  |
| 11.05 | T1 | 국내 게임 | 높음(추정) | 협력사·클라우드 경유 | [INC-2026-1105-T1](Korea/INC-2026-1105-T1_KR.md) |  |
| 11.05 | 한국공인중개사협회 (교육원 홈페이지 서버) | 국내 | 미상 | 미공개 | [INC-2026-1105-KAR-EDU](Korea/INC-2026-1105-KAR-EDU_KR.md) |  |
| 11.05 | 세무법인 에스브이 (세무·경리 플랫폼 자비스) | 국내 | 미상 | 미공개 | [INC-2026-1105-JOBIS](Korea/INC-2026-1105-JOBIS_KR.md) |  |
| 11.05 | 한국디지털거래소 (플라이빗 사내 그룹웨어) | 국내 | 중간(추정) | 협력사·클라우드 경유 (추정) | [INC-2026-1105-FLYBIT](Korea/INC-2026-1105-FLYBIT_KR.md) |  |
| 11.03 | 승리의 여신: 니케 PC 런처 | 국내 게임 | 중간 | 협력사·클라우드 경유 | [INC-2026-1103-NIKKE-LAUNCHER](Korea/INC-2026-1103-NIKKE-LAUNCHER_KR.md) | [보기](deep/INC-2026-1103-NIKKE-LAUNCHER_DEEP_KR.md) |
| 11.03 | 한양증권 | 국내 | 높음(추정) | 협력사·클라우드 경유 (추정) | [INC-2026-1103-HANYANG-SECURITIES](Korea/INC-2026-1103-HANYANG-SECURITIES_KR.md) |  |
| 11.03 | 한패스 (해외송금·한패스모바일) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1103-HANPASS](Korea/INC-2026-1103-HANPASS_KR.md) |  |
| 11.03 | 한게 (쵸콧토랜드 등, 일본) | 해외 게임사 | 미상 | 미공개 | [INC-2026-1103-HANGE](global/INC-2026-1103-HANGE_KR.md) |  |
| 11.02 | 세가 페이브 (ALL.Net·Aime, 일본) | 해외 게임사 | 미상 | 미공개 | [INC-2026-1102-SEGA-FAVE-ALLNET](global/INC-2026-1102-SEGA-FAVE-ALLNET_KR.md) |  |
| 11.02 | 인성데이타 (대구 공공배달앱 대구로) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1102-DAEGURO](Korea/INC-2026-1102-DAEGURO_KR.md) |  |
| 11.01 | 알서포트 (리모트콜 SaaS 운영 사이트) | 국내 | 미상 | 미공개 | [INC-2026-1101-RSUPPORT-REMOTECALL](Korea/INC-2026-1101-RSUPPORT-REMOTECALL_KR.md) |  |
| 10.30 | 브이티코스메틱 (ERP 시스템) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1030-VT-COSMETIC](Korea/INC-2026-1030-VT-COSMETIC_KR.md) |  |
| 10.30 | 동행미디어 시대 (수탁사 머니투데이 경유) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1030-SIDAE-MONEYTODAY](Korea/INC-2026-1030-SIDAE-MONEYTODAY_KR.md) |  |
| 10.30 | 모인 (기업용 해외송금 모인비즈플러스) | 국내 | 미상 | 미공개 | [INC-2026-1030-MOIN](Korea/INC-2026-1030-MOIN_KR.md) |  |
| 10.30 | 현대이지웰 (복지몰 회원정보 조회 API) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1030-HYUNDAI-EZWEL](Korea/INC-2026-1030-HYUNDAI-EZWEL_KR.md) |  |
| 10.30 | 한화시스템 (ICT 부문 내부망) | 국내 | 중간(추정) | 계정·키 사용 | [INC-2026-1030-HANWHA-SYSTEMS](Korea/INC-2026-1030-HANWHA-SYSTEMS_KR.md) |  |
| 10.30 | GS건설 (자이 커뮤니티 시설 예약관리시스템) | 국내 | 미상 | 미공개 | [INC-2026-1030-GS-ENC-XI](Korea/INC-2026-1030-GS-ENC-XI_KR.md) |  |
| 10.29 | SK플래닛 (기프티콘) | 국내 | 미상 | 미공개 | [INC-2026-1029-SKPLANET-GIFTICON](Korea/INC-2026-1029-SKPLANET-GIFTICON_KR.md) |  |
| 10.29 | 마이리얼트립 (여행 플랫폼) | 국내 | 미상 | 미공개 | [INC-2026-1029-MYREALTRIP](Korea/INC-2026-1029-MYREALTRIP_KR.md) |  |
| 10.29 | 진에어 | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1029-JINAIR](Korea/INC-2026-1029-JINAIR_KR.md) |  |
| 10.28 | 온다 (호텔플러스 예약관리 API) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1028-ONDA-HOTELPLUS](Korea/INC-2026-1028-ONDA-HOTELPLUS_KR.md) |  |
| 10.28 | 미래에셋자산운용 (업무용 웹 시스템) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1028-MIRAE-ASSET-AM](Korea/INC-2026-1028-MIRAE-ASSET-AM_KR.md) |  |
| 10.28 | 호텔스토리 (숙박 예약관리 시스템) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1028-HOTELSTORY](Korea/INC-2026-1028-HOTELSTORY_KR.md) |  |
| 10.28 | 고위드 (지출최적화 GWS 구독 결제) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1028-GOWID](Korea/INC-2026-1028-GOWID_KR.md) |  |
| 10.28 | G마켓 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1028-GMARKET](Korea/INC-2026-1028-GMARKET_KR.md) |  |
| 10.27 | Warhorse Studios (체코) | 해외 게임사 | 미상 | 미공개 | [INC-2026-1027-WARHORSE](global/INC-2026-1027-WARHORSE_KR.md) |  |
| 10.27 | 슈피겐코리아 (해외 고객관리 젠데스크) | 국내 | 미상 | 협력사·클라우드 경유 (추정) | [INC-2026-1027-SPIGEN](Korea/INC-2026-1027-SPIGEN_KR.md) |  |
| 10.27 | 부시로드 (뱅드림! 아워 노츠, 일본) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-1027-BUSHIROAD](global/INC-2026-1027-BUSHIROAD_KR.md) |  |
| 10.27 | 빗썸 | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1027-BITHUMB](Korea/INC-2026-1027-BITHUMB_KR.md) |  |
| 10.26 | 미래에셋생명 | 국내 | 미상 | 미공개 | [INC-2026-1026-MIRAE-LIFE](Korea/INC-2026-1026-MIRAE-LIFE_KR.md) |  |
| 10.26 | 반다이남코 그룹 (일본) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-1026-BANDAI-NAMCO](global/INC-2026-1026-BANDAI-NAMCO_KR.md) |  |
| 10.25 | 림스연구소 (심리검사 홈페이지) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1025-LCSI](Korea/INC-2026-1025-LCSI_KR.md) |  |
| 10.25 | 스푼 (기프티엘 모바일 상품권) | 국내 | 미상 | 미공개 | [INC-2026-1025-GIFTYL](Korea/INC-2026-1025-GIFTYL_KR.md) |  |
| 10.24 | 티켓베이 | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1024-TICKETBAY](Korea/INC-2026-1024-TICKETBAY_KR.md) |  |
| 10.23 | 심폴 (식물 전문 쇼핑몰) | 국내 | 미상 | 미공개 | [INC-2026-1023-SIMPOL](Korea/INC-2026-1023-SIMPOL_KR.md) |  |
| 10.23 | 국립부경대학교 (등록금 수납 캠퍼스e모아 시스템) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-1023-PUKYONG-UNIV](Korea/INC-2026-1023-PUKYONG-UNIV_KR.md) |  |
| 10.23 | 한진정보통신 (ITSM 사이트) | 국내 | 미상 | 미공개 | [INC-2026-1023-HANJIN-INFO](Korea/INC-2026-1023-HANJIN-INFO_KR.md) |  |
| 10.23 | 굿스마일컴퍼니 (일본) | 해외 게임사 | 중간 | 웹·API 직접 공략 | [INC-2026-1023-GOOD-SMILE](global/INC-2026-1023-GOOD-SMILE_KR.md) |  |
| 10.23 | 대한항공·아시아나 (아마데우스) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1023-AMADEUS-KAL-ASIANA](Korea/INC-2026-1023-AMADEUS-KAL-ASIANA_KR.md) |  |
| 10.22 | 연세대학교 (연세포털서비스) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1022-YONSEI-UNIV](Korea/INC-2026-1022-YONSEI-UNIV_KR.md) |  |
| 10.22 | 놀유니버스 (임직원 조회·구 인터파크투어 국내숙소) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1022-NOL-UNIVERSE](Korea/INC-2026-1022-NOL-UNIVERSE_KR.md) |  |
| 10.22 | 미트리 (온라인몰 회원·파트너 회원) | 국내 | 미상 | 미공개 | [INC-2026-1022-MITRI](Korea/INC-2026-1022-MITRI_KR.md) |  |
| 10.22 | 국제예술대학교 (홈페이지) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1022-KUKJE-ARTS-UNIV](Korea/INC-2026-1022-KUKJE-ARTS-UNIV_KR.md) |  |
| 10.22 | 한국국제교류재단 (홍보 메일 시스템) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-1022-KOREA-FOUNDATION](Korea/INC-2026-1022-KOREA-FOUNDATION_KR.md) |  |
| 10.22 | 캡콤 (일본) | 해외 게임사 | 미상 | 미공개 | [INC-2026-1022-CAPCOM](global/INC-2026-1022-CAPCOM_KR.md) |  |
| 10.21 | 웅진컴퍼스 (놀이의발견) | 국내 | 미상 | 미공개 | [INC-2026-1021-WOONGJIN-COMPASS](Korea/INC-2026-1021-WOONGJIN-COMPASS_KR.md) |  |
| 10.21 | 코베이옥션 (관리자 사이트) | 국내 | 미상 | 미공개 | [INC-2026-1021-KOBAY-AUCTION](Korea/INC-2026-1021-KOBAY-AUCTION_KR.md) |  |
| 10.19 | 스퀘어 에닉스 (일본) | 해외 게임사 | 낮음 | 계정·키 사용 | [INC-2026-1019-SQUARE-ENIX](global/INC-2026-1019-SQUARE-ENIX_KR.md) |  |
| 10.18 | 하이브 | 국내 | 중간(추정) | 협력사·클라우드 경유 (추정) | [INC-2026-1018-HYBE](Korea/INC-2026-1018-HYBE_KR.md) |  |
| 10.17 | 태광네트웍정보 (업무용 마이크로소프트 365 원드라이브) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1017-TAEKWANG-NETINFO](Korea/INC-2026-1017-TAEKWANG-NETINFO_KR.md) |  |
| 10.17 | 대신증권 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1017-DAISHIN-SECURITIES](Korea/INC-2026-1017-DAISHIN-SECURITIES_KR.md) |  |
| 10.16 | KG에프앤비 (할리스 멤버십) | 국내 | 미상 | 미공개 | [INC-2026-1016-HOLLYS](Korea/INC-2026-1016-HOLLYS_KR.md) |  |
| 10.15 | 더존비즈온 | 국내 | 높음 | 계정·키 사용 | [INC-2026-1015-DOUZONE](Korea/INC-2026-1015-DOUZONE_KR.md) |  |
| 10.14 | 식품의약품안전처·한국의약품안전관리원 (의약품안전나라) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1014-MFDS-NEDRUG](Korea/INC-2026-1014-MFDS-NEDRUG_KR.md) |  |
| 10.14 | 금융권 16개사 | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-1014-FINANCE-16](Korea/INC-2026-1014-FINANCE-16_KR.md) | [보기](deep/INC-2026-1014-FINANCE-16_DEEP_KR.md) |
| 10.12 | 해운·항만 38개사 | 국내 | 중간(추정) | 협력사·클라우드 경유 (추정) | [INC-2026-1012-SHIPPING-38](Korea/INC-2026-1012-SHIPPING-38_KR.md) |  |
| 10.09 | 바른컴퍼니 (바른손M카드 등 모바일 청첩장) | 국내 | 미상 | 미공개 | [INC-2026-1009-BARUNSON-MCARD](Korea/INC-2026-1009-BARUNSON-MCARD_KR.md) |  |
| 10.08 | 크릭 (학회 회원관리 위탁, 대한건축학회 등 학회 6곳+) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-1008-CREEK-SOCIETIES](Korea/INC-2026-1008-CREEK-SOCIETIES_KR.md) |  |
| 10.07 | 시도교육청·학교 (학습용 구글 워크스페이스) | 국내 | 미상 | 계정·키 사용 | [INC-2026-1007-EDU-GOOGLE-ACCT](Korea/INC-2026-1007-EDU-GOOGLE-ACCT_KR.md) |  |
| 10.06 | 여의도순복음교회 (ERP·성도 정보) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-1006-YOIDO-FGC](Korea/INC-2026-1006-YOIDO-FGC_KR.md) |  |
| 10.06 | 사랑의교회 (그룹웨어·ERP) | 국내 | 중간 | 계정·키 사용 | [INC-2026-1006-SARANG-CHURCH](Korea/INC-2026-1006-SARANG-CHURCH_KR.md) |  |
| 10.05 | 서울사이버대학교 (재학생·교직원 정보) | 국내 | 미상 | 미공개 | [INC-2026-1005-SEOUL-CYBER-UNIV](Korea/INC-2026-1005-SEOUL-CYBER-UNIV_KR.md) |  |
| 10.05 | 법무법인(유한) 현 (업무용 이메일) | 국내 | 미상 | 계정·키 사용 (추정) | [INC-2026-1005-HYUN-LAW](Korea/INC-2026-1005-HYUN-LAW_KR.md) |  |
| 09.30 | 파르나스호텔앤리조트 (파르나스 리워즈) | 국내 | 미상 | 미공개 | [INC-2026-0930-PARNAS](Korea/INC-2026-0930-PARNAS_KR.md) |  |
| 09.29 | 행정안전부 (정부24) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0929-GOV24](Korea/INC-2026-0929-GOV24_KR.md) | [보기](deep/INC-2026-0929-GOV24_DEEP_KR.md) |
| 09.29 | 드림에이지 (아키텍트: 랜드 오브 엑자일) | 국내 게임 | 미상 | 미공개 | [INC-2026-0929-DREAMAGE-ARCHITECT](Korea/INC-2026-0929-DREAMAGE-ARCHITECT_KR.md) |  |
| 09.28 | 한국은행 (외부 온라인 연수 위탁업체) | 국내 | 중간(추정) | 협력사·클라우드 경유 | [INC-2026-0928-BOK-EDU-VENDOR](Korea/INC-2026-0928-BOK-EDU-VENDOR_KR.md) |  |
| 09.24 | 맑은소프트 (교육 LMS) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-0924-MALGNSOFT-LMS](Korea/INC-2026-0924-MALGNSOFT-LMS_KR.md) |  |
| 09.23 | 가비아 | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0923-GABIA](Korea/INC-2026-0923-GABIA_KR.md) |  |
| 09.23 | 보령제대혈은행 | 국내 | 미상 | 미공개 | [INC-2026-0923-BORYUNG-CORDBLOOD](Korea/INC-2026-0923-BORYUNG-CORDBLOOD_KR.md) |  |
| 09.21 | 퓨쳐스콜레 (라이브클래스) | 국내 | 미상 | 미공개 | [INC-2026-0921-FUTURESCHOLE-LIVECLS](Korea/INC-2026-0921-FUTURESCHOLE-LIVECLS_KR.md) |  |
| 09.18 | 생각하는황소 (시험 예약 사이트) | 국내 | 미상 | 미공개 | [INC-2026-0918-THINKING-BULL](Korea/INC-2026-0918-THINKING-BULL_KR.md) |  |
| 09.17 | 이토마토 (뉴스토마토·토마토TV 로그인) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0917-ETOMATO](Korea/INC-2026-0917-ETOMATO_KR.md) |  |
| 09.16 | 한국지역정보개발원 (웹메일) | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-0916-KLID-WEBMAIL](Korea/INC-2026-0916-KLID-WEBMAIL_KR.md) |  |
| 09.16 | 카카오게임즈 (파트너스·RINK) | 국내 게임 | 미상 | 웹·API 직접 공략 | [INC-2026-0916-KAKAOGAMES](Korea/INC-2026-0916-KAKAOGAMES_KR.md) |  |
| 09.16 | 아이오트러스트 (디센트) | 국내 | 미상 | 미공개 | [INC-2026-0916-DCENT](Korea/INC-2026-0916-DCENT_KR.md) |  |
| 09.10 | 인천광역시 (물품관리 용역 협력사 A사) | 국내 | 미상 | 협력사·클라우드 경유 | [INC-2026-0910-INCHEON-CITY](Korea/INC-2026-0910-INCHEON-CITY_KR.md) |  |
| 09.10 | 앱튜브 (하이타이 앱) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-0910-HITAI](Korea/INC-2026-0910-HITAI_KR.md) |  |
| 09.09 | 토스페이먼츠 | 국내 | 낮음 | 계정·키 사용 | [INC-2026-0909-TOSS-PAYMENTS](Korea/INC-2026-0909-TOSS-PAYMENTS_KR.md) |  |
| 09.09 | 코엠페이먼츠 (PG 결제 시스템) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-0909-KOEM-PAYMENTS](Korea/INC-2026-0909-KOEM-PAYMENTS_KR.md) |  |
| 09.09 | 고진모터스 (아우디 공식 딜러 사내 서버) | 국내 | 미상 | 미공개 | [INC-2026-0909-GOJIN-MOTORS](Korea/INC-2026-0909-GOJIN-MOTORS_KR.md) |  |
| 09.06 | 위버스컴퍼니 (위버스) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0906-WEVERSE](Korea/INC-2026-0906-WEVERSE_KR.md) | [보기](deep/INC-2026-0906-WEVERSE_DEEP_KR.md) |
| 09.02 | SK이노베이션 (사내 업무 시스템) | 국내 | 미상 | 미공개 | [INC-2026-0902-SK-INNOVATION](Korea/INC-2026-0902-SK-INNOVATION_KR.md) |  |
| 08.31 | 롯데케미칼 (공사관리시스템 ECOMS) | 국내 | 미상 | 미공개 | [INC-2026-0831-LOTTE-CHEMICAL](Korea/INC-2026-0831-LOTTE-CHEMICAL_KR.md) |  |
| 08.30 | 무신사 (29CM) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0830-29CM](Korea/INC-2026-0830-29CM_KR.md) |  |
| 08.27 | 대항병원 (홈페이지) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-0827-DAEHANG-HOSPITAL](Korea/INC-2026-0827-DAEHANG-HOSPITAL_KR.md) |  |
| 08.26 | 한국도심공항 (공식 홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-0826-KCAT](Korea/INC-2026-0826-KCAT_KR.md) |  |
| 08.25 | 메크로스 (통합관리자 시스템) | 국내 | 중간 | 계정·키 사용 | [INC-2026-0825-MECROSS](Korea/INC-2026-0825-MECROSS_KR.md) |  |
| 08.21 | 정상제이엘에스 (정상어학원 회원 시스템) | 국내 | 미상 | 미공개 | [INC-2026-0821-JUNGSANG-JLS](Korea/INC-2026-0821-JUNGSANG-JLS_KR.md) |  |
| 08.18 | 플라이 (배달대행 재수탁사) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-0818-PLY](Korea/INC-2026-0818-PLY_KR.md) | [보기](deep/INC-2026-0818-PLY_DEEP_KR.md) |
| 08.17 | 포켓몬센터 영국·독일 온라인 스토어 (CEVA Logistics 경유, 영국·독일) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-0817-POKEMON-CENTER](global/INC-2026-0817-POKEMON-CENTER_KR.md) |  |
| 08.15 | 서강대학교 (통합 로그인·포털 SAINT) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-0815-SOGANG-UNIV](Korea/INC-2026-0815-SOGANG-UNIV_KR.md) |  |
| 08.10 | Valve (Steam 하드웨어 유럽 구매자, 미국) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-0810-VALVE-STEAM](global/INC-2026-0810-VALVE-STEAM_KR.md) |  |
| 08.09 | 한일레저 (솔모로CC) | 국내 | 미상 | 미공개 | [INC-2026-0809-SOLMORO-CC](Korea/INC-2026-0809-SOLMORO-CC_KR.md) |  |
| 08.09 | 이브로드캐스팅 (삼프로TV 앱) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-0809-SAMPRO-TV](Korea/INC-2026-0809-SAMPRO-TV_KR.md) |  |
| 08.05 | 국제약품 (사내 전산) | 국내 | 미상 | 미공개 | [INC-2026-0805-KUKJE-PHARMA](Korea/INC-2026-0805-KUKJE-PHARMA_KR.md) |  |
| 07.30 | 천룡컨트리클럽 (회원 시스템·홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-0730-CHEONRYONG-CC](Korea/INC-2026-0730-CHEONRYONG-CC_KR.md) |  |
| 07.28 | 타카라토미 (듀얼 마스터즈 서포트 앱, 일본) | 해외 게임사 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0728-TAKARA-TOMY-DM-APP](global/INC-2026-0728-TAKARA-TOMY-DM-APP_KR.md) |  |
| 07.28 | 멜로밍 | 국내 | 중간(추정) | 계정·키 사용 | [INC-2026-0728-MELLOMING](Korea/INC-2026-0728-MELLOMING_KR.md) |  |
| 07.27 | 위메이드 (위믹스재단 WEMIX$) | 국내 게임 | 낮음 | 웹·API 직접 공략 | [INC-2026-0727-WEMADE-WEMIX](Korea/INC-2026-0727-WEMADE-WEMIX_KR.md) | [보기](deep/INC-2026-0727-WEMADE-WEMIX_DEEP_KR.md) |
| 07.26 | 채비 (전기차 충전 앱·회원 시스템) | 국내 | 미상 | 미공개 | [INC-2026-0726-CHAEVI](Korea/INC-2026-0726-CHAEVI_KR.md) |  |
| 07.24 | 국군의무사령부 (모바일 의료영상시스템 PACS) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-0724-AFMC-PACS](Korea/INC-2026-0724-AFMC-PACS_KR.md) |  |
| 07.22 | 정보통신기획평가원 (개인정보 접속기록관리 시스템 등 5개 시스템) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-0722-IITP](Korea/INC-2026-0722-IITP_KR.md) |  |
| 07.20 | 외교부 (국립외교원) | 국내 | 높음 | 웹·API 직접 공략 | [INC-2026-0720-MOFA-KNDA](Korea/INC-2026-0720-MOFA-KNDA_KR.md) |  |
| 07.11 | 뉴지스탁 | 국내 | 중간 | 계정·키 사용 | [INC-2026-0711-NEWSYSTOCK](Korea/INC-2026-0711-NEWSYSTOCK_KR.md) |  |
| 07.10 | 크레소티 (이지스캐너·팜다큐) | 국내 | 미상 | 미공개 | [INC-2026-0710-CRESOTI](Korea/INC-2026-0710-CRESOTI_KR.md) |  |
| 06.30 | 마크로밀엠브레인 (패널파워) | 국내 | 낮음 | 계정·키 사용 | [INC-2026-0630-PANELPOWER](Korea/INC-2026-0630-PANELPOWER_KR.md) |  |
| 06.26 | 한국식품산업협회 (교육 사이트 LMS) | 국내 | 미상 | 미공개 | [INC-2026-0626-KFIA-LMS](Korea/INC-2026-0626-KFIA-LMS_KR.md) |  |
| 06.17 | 중소벤처기업부·창업진흥원 (모두의 창업 플랫폼) | 국내 | 낮음 | 웹·API 직접 공략 | [INC-2026-0617-MSS-MODU-STARTUP](Korea/INC-2026-0617-MSS-MODU-STARTUP_KR.md) |  |
| 06.15 | 닌텐도 오브 아메리카 (TinyPulse 직원 설문, 미국) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-0615-NINTENDO-TINYPULSE](global/INC-2026-0615-NINTENDO-TINYPULSE_KR.md) |  |
| 06.11 | 데이원컴퍼니 (패스트캠퍼스) | 국내 | 중간(추정) | 계정·키 사용 | [INC-2026-0611-DAY1-FASTCAMPUS](Korea/INC-2026-0611-DAY1-FASTCAMPUS_KR.md) |  |
| 06.05 | BGF네트웍스 (CU 택배) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0605-CU-POST](Korea/INC-2026-0605-CU-POST_KR.md) |  |
| 06.04 | 비주얼아츠 (Key 『anemoi』, 일본) | 해외 게임사 | 중간 | 계정·키 사용 | [INC-2026-0604-VISUAL-ARTS](global/INC-2026-0604-VISUAL-ARTS_KR.md) |  |
| 06.04 | 국내 유명 성형외과 (실명 미공개, 환자 정보) | 국내 | 미상 | 미공개 | [INC-2026-0604-PLASTIC-SURGERY-0604](Korea/INC-2026-0604-PLASTIC-SURGERY-0604_KR.md) |  |
| 06.03 | 티빙 | 국내 | 중간(추정) | 계정·키 사용 | [INC-2026-0603-TVING](Korea/INC-2026-0603-TVING_KR.md) |  |
| 05.21 | 행정안전부 (1365 자원봉사포털) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0521-1365-PORTAL](Korea/INC-2026-0521-1365-PORTAL_KR.md) |  |
| 05.11 | 브레이브모바일 (숨고) | 국내 | 미상 | 미공개 | [INC-2026-0511-SOOMGO](Korea/INC-2026-0511-SOOMGO_KR.md) |  |
| 05.08 | GFN.am (지포스 나우 아르메니아 운영사, 아르메니아) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-0508-GFN-AM-GEFORCE-NOW](global/INC-2026-0508-GFN-AM-GEFORCE-NOW_KR.md) |  |
| 04.18 | 리앤리컨트리클럽 (홈페이지) | 국내 | 미상 | 웹·API 직접 공략 (추정) | [INC-2026-0418-LEE-N-LEE-CC](Korea/INC-2026-0418-LEE-N-LEE-CC_KR.md) |  |
| 04.17 | 외교부 (DDoS) | 국내 | 중간 | 웹·API 직접 공략 | [INC-2026-0417-MOFA-DDOS](Korea/INC-2026-0417-MOFA-DDOS_KR.md) |  |
| 04.11 | Rockstar Games (미국) | 해외 게임사 | 중간 | 협력사·클라우드 경유 | [INC-2026-0411-ROCKSTAR-GAMES](global/INC-2026-0411-ROCKSTAR-GAMES_KR.md) |  |
| 04.09 | SK이노베이션 E&S (내부 서버) | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-0409-SK-INNOVATION-ES](Korea/INC-2026-0409-SK-INNOVATION-ES_KR.md) |  |
| 04.09 | 조이시티 | 국내 게임 | 미상 | 미공개 | [INC-2026-0409-JOYCITY](Korea/INC-2026-0409-JOYCITY_KR.md) |  |
| 04.08 | 액션파워 (다글로) | 국내 | 미상 | 미공개 | [INC-2026-0408-DAGLO](Korea/INC-2026-0408-DAGLO_KR.md) |  |
| 03.27 | 엠에스아이대부 (내부 시스템) | 국내 | 미상 | 미공개 | [INC-2026-0327-MSI-LOAN](Korea/INC-2026-0327-MSI-LOAN_KR.md) |  |
| 03.27 | 우아한형제들 (배달의민족) | 국내 | 중간 | 협력사·클라우드 경유 | [INC-2026-0327-BAEMIN](Korea/INC-2026-0327-BAEMIN_KR.md) |  |
| 03.24 | 진학사 (캐치) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0324-CATCH](Korea/INC-2026-0324-CATCH_KR.md) |  |
| 03.22 | 앤알캐피탈대부 (고객 관리 서버) | 국내 | 중간(추정) | 계정·키 사용 (추정) | [INC-2026-0322-NR-CAPITAL](Korea/INC-2026-0322-NR-CAPITAL_KR.md) |  |
| 03.12 | 삼성물산 (SSF샵) | 국내 | 낮음 | 계정·키 사용 | [INC-2026-0312-SSF-SHOP](Korea/INC-2026-0312-SSF-SHOP_KR.md) |  |
| 03.06 | 선우 (결혼정보 서비스 커플닷넷) | 국내 | 미상 | 미공개 | [INC-2026-0306-SUNWOO-COUPLENET](Korea/INC-2026-0306-SUNWOO-COUPLENET_KR.md) |  |
| 03.03 | Cloud Imperium Games (스타 시티즌, 영국) | 해외 게임사 | 미상 | 미공개 | [INC-2026-0303-CLOUD-IMPERIUM](global/INC-2026-0303-CLOUD-IMPERIUM_KR.md) |  |
| 03.01 | 경희대학교 (포털 인포21) | 국내 | 낮음 | 계정·키 사용 | [INC-2026-0301-KYUNGHEE-UNIV](Korea/INC-2026-0301-KYUNGHEE-UNIV_KR.md) |  |
| 02.04 | 피에스테크놀러지 (Pure Surface Technology, ULVAC 한국 자회사) | 국내 | 미상 | 미공개 | [INC-2026-0204-PURE-SURFACE-TECH](Korea/INC-2026-0204-PURE-SURFACE-TECH_KR.md) |  |
| 01.30 | 서울시설공단 (공공자전거 따릉이) | 국내 | 낮음(추정) | 웹·API 직접 공략 | [INC-2026-0130-SEOUL-BIKE-DDAREUNGI](Korea/INC-2026-0130-SEOUL-BIKE-DDAREUNGI_KR.md) |  |
| 01.29 | 강원대학교병원 | 국내 | 미상 | 미공개 | [INC-2026-0129-KNUH-GANGWON](Korea/INC-2026-0129-KNUH-GANGWON_KR.md) |  |
| 01.27 | 전남대학교병원 | 국내 | 미상 | 미공개 | [INC-2026-0127-CNUH](Korea/INC-2026-0127-CNUH_KR.md) |  |
| 01.12 | 교원그룹 | 국내 | 낮음(추정) | 웹·API 직접 공략 (추정) | [INC-2026-0112-KYOWON](Korea/INC-2026-0112-KYOWON_KR.md) | [보기](deep/INC-2026-0112-KYOWON_DEEP_KR.md) |
| 01.05 | 인하대학교 (학사정보시스템·대표 홈페이지) | 국내 | 미상 | 미공개 | [INC-2026-0105-INHA-UNIV](Korea/INC-2026-0105-INHA-UNIV_KR.md) |  |

## 새 사고 추가 방법

1. 보고서 2장 표에 행을 추가합니다.
2. 같은 형식으로 `Korea/INC-2026-MMDD-대상_KR.md`(해외 게임사는 `global/`)를 만듭니다.
3. 공개 자료에서 공격 기법을 찾아 "공격 기법" 섹션을 채웁니다. 없으면 미공개와 찾아본 곳을 적습니다.
4. 공격 기법과 무너진 통제를 보고 재발 방지 점검 포인트를 2~3줄 씁니다.
5. 이 목록과 `index.json`에 한 줄씩 추가합니다 (최신순).

## 라이선스와 출처 표기

| 대상 | 라이선스 |
|---|---|
| 기록(`Korea/`, `global/`, `deep/`, `analysis/`), README, STATS, `index.json` | [CC BY 4.0](LICENSE) |
| 스크립트(`scripts/`) | [MIT](scripts/LICENSE) |

상업적 이용·수정·재배포 모두 됩니다. 단, **활용할 때는 반드시 출처를 표기**해야 합니다(CC BY 4.0의 저작자 표시 조건).

### 출처 표기 방법

다음 네 가지를 넣어 주세요.

1. 저작자: ryan1a84
2. 자료 이름과 링크: 「2026년 보안사고 기록 (건별)」, https://github.com/ryan1a84/cyber-security-incidents
3. 라이선스: CC BY 4.0
4. 수정 여부: 내용을 고치거나 다시 가공했다면 그 사실

표기 예시:

```
출처: ryan1a84, 「2026년 보안사고 기록 (건별)」, https://github.com/ryan1a84/cyber-security-incidents (CC BY 4.0)
```

기록 한 건만 인용할 때는 사고 ID와 파일 링크를 붙입니다.

```
출처: ryan1a84, 「2026년 보안사고 기록 (건별)」 INC-2026-0112-KYOWON, https://github.com/ryan1a84/cyber-security-incidents/blob/main/Korea/INC-2026-0112-KYOWON_KR.md (CC BY 4.0)
```

수치를 가공하거나 표·차트로 다시 그렸을 때는 끝에 `일부 수정`(또는 `재가공`)을 덧붙입니다. 논문·보고서에서 인용할 때는 저장소의 [CITATION.cff](CITATION.cff)를 쓰면 됩니다(GitHub 오른쪽 "Cite this repository").

### 라이선스 밖의 것

- 각 기록의 "참고 자료"에 링크한 기사·공지·보고서 원문은 각 저작권자의 것이며 이 라이선스 대상이 아닙니다. 원문을 옮겨 쓸 때는 원 출처의 조건을 따르세요.
- 회사·기관 이름과 상표는 각 소유자의 것입니다.
- 이 기록은 공개 자료를 바탕으로 정리했으며 정확성을 보증하지 않습니다(라이선스 5조). 근거 태그(`[공식]`·`[보도]`·`[주장]`·`[추정]`)를 함께 확인해 주세요.
