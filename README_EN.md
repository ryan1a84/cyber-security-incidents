한국어: [README.md](README.md)

# 2026 Security Incident Records (per incident)

These records split the 382 incidents in the Chapter 2 table and the 422 overseas incidents in Chapter 5 and the Appendix of the report "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)" into one file per incident.

- 342 domestic, 16 domestic game companies, 24 overseas game companies (list below)
- The list of 422 overseas incidents is in [global/README_EN.md](global/README_EN.md). `index.json` contains both, distinguished by `kind` (국내 / 국내 게임 / 해외 게임사 / 해외: Domestic / Domestic Game / Overseas Game Company / Overseas).
- Incidents left out of the table (attacker claims, not hacking, original source unconfirmed) and the reasons are in [analysis/](analysis/).
- Counts and shares are in [STATS_EN.md](STATS_EN.md), regenerated daily from `index.json` by `scripts/make_stats.py`.
- License: records and data are CC BY 4.0, scripts are MIT. Please [credit the source](#license-and-attribution) whenever you use them.
- Record date: 2026-12-23 (by disclosure date, newest first)

## Folder Layout

| Location | Contents |
|---|---|
| [Korea/](Korea/) | Domestic and domestic game company records (Korean, English) |
| [global/](global/README_EN.md) | Overseas and overseas game company records (Korean, English) |
| [deep/](deep/) | Deep analysis of major incidents |
| [analysis/](analysis/) | Incidents left out of the table, with reasons |
| [scripts/](scripts/) | Statistics script |
| `index.json` | Full list (machine-readable); `file` holds each record's path |
| [STATS_EN.md](STATS_EN.md) | Counts and shares |

## File Conventions

- Filename: `INC-2026-MMDD-TARGET_KR.md` / `_EN.md` (Korean / English) (MMDD is the disclosure date). Domestic and domestic game company records go in `Korea/`; overseas and overseas game company records go in `global/`.
- Follows the `CTI-YYYY-MMDD-TARGET_LANG.md` convention of the reference repository.
- `index.json`: the same list in machine-readable form.

## Structure of a Record

1. Summary: damage + cause
2. Metadata table: occurred/disclosed dates, type, damage, cause, impact scale, attack cost, initial access path, failed control, ATT&CK initial access, evidence tags
3. Incident Overview: account from report section 3.8 (some from 3.1–3.7)
4. Detailed Analysis: only for incidents covered separately in report sections 3.1–3.7
5. Attack Techniques: intrusion, spread and exfiltration methods given in public sources. Each sentence has an evidence tag and source link. If not revealed, "undisclosed" and where we looked
6. Prevention Checkpoints: 2–3 lines on blocking the point breached in this incident, catching it earlier, and reducing damage. For cause-undisclosed incidents, 1–2 lines based on the failed control. Lines relying on an inferred path are marked (based on inferred path). Deep-analysis incidents link to recommendations by Development/Operations/Management
7. References: sources from report Chapter 10 and material found while researching attack techniques

## Deep Analysis (deep/)

Major incidents are analyzed separately in `deep/{Incident ID}_DEEP_KR.md` / `_DEEP_EN.md`. The link is at the end of "Attack Techniques" in the corresponding record.

- Structure: Key Findings (Confirmed/Unconfirmed separated), Timeline, Attack Techniques and ATT&CK mapping, Threat Actor, Impact, Detection and Prevention Recommendations (Development/Operations/Management), plus Accounts, Virtual Currency, Client and Cheats perspective for game companies, Sources
- Selection criteria: incidents with low attack cost × large damage, and domestic game company incidents with large damage or wide ripple effects, where public material is sufficient

## Classification Criteria

- Attack cost (used instead of severity): Low = unauthenticated lookup, brute force, exposed keys, unpatched / Medium = stolen accounts/sessions, via outsourced processor/vendor/cloud / High = zero-day, isolation bypass / Unknown = path undisclosed. If the path is only partly disclosed, (inferred).
- Initial access path (attacker view): Direct web/API attack / Use of accounts/keys / Via vendor/cloud / Undisclosed
- Failed control (practitioner view): Authentication/authorization / Vendor/cloud access / Accounts/keys/sessions / Patching / Assets/data / Distribution integrity / Availability / Undisclosed
- ATT&CK initial access: mechanically mapped from the path (T1190, T1078, T1199). All are inferred.
- Evidence tags: [Official] company or agency announcement, [Reported] media reports, [Claimed] attacker or third-party claims (unverified), [Inferred] this record's judgment
- Evidence level and damage size are marked separately. Even if damage is large, if the only evidence is [Reported], it stays that way.
- The disclosure date is the earliest of the company notice, the report to authorities, and the first media report. On 2026-12-15, 5 incidents were corrected and their incident IDs changed (Hyundai Card 1206→1208, Internet Post Office 1125→1127, Yellow Umbrella 1110→1114, Lezhin Comics 1130→1203, SOOP 1206→1209). On 2026-12-16, 3 more were corrected (KEPCO 1122→1120, Happy ICT 1211→1207, Cashwalk 1101→1203: the occurrence date had been recorded as the disclosure date).

Attack cost distribution (domestic and game companies, incl. inferred): Low 124, Medium 74, High 5, Unknown 170
Attack techniques: confirmed from public sources 217, undisclosed 156

## List

| Disclosed | Target | Category | Attack Cost | Initial Access Path | Record | Deep |
|---|---|---|---|---|---|---|
| 12.22 | IKEA Korea (이케아코리아) (review vendor Yotpo) | Domestic | Medium | Via vendor/cloud | [INC-2026-1222-IKEA-KOREA-YOTPO](Korea/INC-2026-1222-IKEA-KOREA-YOTPO_EN.md) |  |
| 12.22 | Ardian (아디안) (Korean clients, French HQ CRM) | Domestic | Unknown | Undisclosed | [INC-2026-1222-ARDIAN-KOREA](Korea/INC-2026-1222-ARDIAN-KOREA_EN.md) |  |
| 12.22 | Read&Talk (리드앤톡) (English learning program) | Domestic | Unknown | Undisclosed | [INC-2026-1222-READ-AND-TALK](Korea/INC-2026-1222-READ-AND-TALK_EN.md) |  |
| 12.22 | Rolex Korea (한국로렉스) (Swiss headquarters IT systems) | Domestic | Unknown | Undisclosed | [INC-2026-1222-ROLEX-KOREA](Korea/INC-2026-1222-ROLEX-KOREA_EN.md) |  |
| 12.22 | NineView (나인뷰) (stock education platform Najuda / Najuda School) | Domestic | Low (inferred) | Direct web/API attack | [INC-2026-1222-NINEVIEW-NAJUDA](Korea/INC-2026-1222-NINEVIEW-NAJUDA_EN.md) |  |
| 12.22 | Megazone (메가존) (HostingKR domain service) | Domestic | Unknown | Undisclosed | [INC-2026-1222-MEGAZONE-HOSTINGKR](Korea/INC-2026-1222-MEGAZONE-HOSTINGKR_EN.md) |  |
| 12.21 | SQIsoft (에스큐아이소프트) (Eligaorder, cafeteria and in-house cafe ordering and payment) | Domestic | Unknown | Undisclosed | [INC-2026-1221-SQISOFT-ELIGAORDER](Korea/INC-2026-1221-SQISOFT-ELIGAORDER_EN.md) |  |
| 12.21 | Tidesquare (타이드스퀘어) (travel platform Tourvis) | Domestic | Low | Direct web/API attack | [INC-2026-1221-TOURVIS](Korea/INC-2026-1221-TOURVIS_EN.md) |  |
| 12.21 | 9 agencies funded by Jeonbuk State (전북특별자치도 산하 출연기관) (shared public-agency work system, messenger server) | Domestic | Unknown | Undisclosed | [INC-2026-1221-JEONBUK-AGENCIES-MESSENGER](Korea/INC-2026-1221-JEONBUK-AGENCIES-MESSENGER_EN.md) |  |
| 12.21 | Hankyung.com (한경닷컴) (integrated member management system) | Domestic | Unknown | Undisclosed | [INC-2026-1221-HANKYUNG-COM](Korea/INC-2026-1221-HANKYUNG-COM_EN.md) |  |
| 12.21 | Upstage (업스테이지) (Upstage Console developer portal) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1221-UPSTAGE-CONSOLE](Korea/INC-2026-1221-UPSTAGE-CONSOLE_EN.md) |  |
| 12.21 | Hyundai Motor Securities (현대차증권) (non-login lookup on mobile website) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1221-HYUNDAI-CAR-SECURITIES](Korea/INC-2026-1221-HYUNDAI-CAR-SECURITIES_EN.md) |  |
| 12.20 | Juno Beauty (준오뷰티) (Juno Hair official website) | Domestic | Unknown | Undisclosed | [INC-2026-1220-JUNO-HAIR](Korea/INC-2026-1220-JUNO-HAIR_EN.md) |  |
| 12.20 | HRD Korea (한국산업인력공단) (NCS and Job Competency Bank websites) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1220-HRDK-NCS](Korea/INC-2026-1220-HRDK-NCS_EN.md) |  |
| 12.20 | Korea Hydro & Nuclear Power (한국수력원자력; Qualified Supplier Management System website) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1220-KHNP](Korea/INC-2026-1220-KHNP_EN.md) |  |
| 12.19 | Babaground (바바그라운드) (travel platform Noneunbeop, 노는법) | Domestic | Medium | Use of accounts/keys | [INC-2026-1219-NONEUNBEOP](Korea/INC-2026-1219-NONEUNBEOP_EN.md) |  |
| 12.19 | Seoul National University TEPS Committee (서울대 텝스관리위원회; TEPS website) | Domestic | Unknown | Undisclosed | [INC-2026-1219-SNU-TEPS](Korea/INC-2026-1219-SNU-TEPS_EN.md) |  |
| 12.18 | The Korea Economic Daily (한국경제신문; KED Global) | Domestic | Unknown | Undisclosed | [INC-2026-1218-HANKYUNG-KED-GLOBAL](Korea/INC-2026-1218-HANKYUNG-KED-GLOBAL_EN.md) |  |
| 12.18 | Dongsung Pharmaceutical (동성제약) | Domestic | Unknown | Undisclosed | [INC-2026-1218-DONGSUNG-PHARM](Korea/INC-2026-1218-DONGSUNG-PHARM_EN.md) |  |
| 12.18 | POSCO E&C (포스코이앤씨) (The Sharp website) | Domestic | Unknown | Undisclosed | [INC-2026-1218-POSCO-ENC-THESHARP](Korea/INC-2026-1218-POSCO-ENC-THESHARP_EN.md) |  |
| 12.18 | Korea Federation of Savings Banks (저축은행중앙회) (ad review system) | Domestic | Medium | Use of accounts/keys | [INC-2026-1218-FSB-AD-REVIEW](Korea/INC-2026-1218-FSB-AD-REVIEW_EN.md) |  |
| 12.18 | Kyung Hee University (경희대학교) (portal and Info21) | Domestic | Unknown | Undisclosed | [INC-2026-1218-KYUNGHEE-UNIV-INFO21](Korea/INC-2026-1218-KYUNGHEE-UNIV-INFO21_EN.md) |  |
| 12.18 | Mobirix (모비릭스) | Domestic Game | Low(inferred) | Use of accounts/keys | [INC-2026-1218-MOBIRIX](Korea/INC-2026-1218-MOBIRIX_EN.md) |  |
| 12.18 | Webzen (웹젠; MU Monarch operations server, external contractor) | Domestic Game | Medium | Via vendor/cloud | [INC-2026-1218-WEBZEN-MU-MONARCH](Korea/INC-2026-1218-WEBZEN-MU-MONARCH_EN.md) |  |
| 12.18 | Korea Water Resources Corporation (한국수자원공사; e-procurement, HR, waterworks systems) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1218-KWATER](Korea/INC-2026-1218-KWATER_EN.md) |  |
| 12.18 | Hancom WITH (한컴위드; homepage and unused email backup server) | Domestic | Unknown | Undisclosed | [INC-2026-1218-HANCOM-WITH](Korea/INC-2026-1218-HANCOM-WITH_EN.md) |  |
| 12.17 | KONAMI (official store Konami Style, Japan) | Overseas Game Company | Unknown | Undisclosed | [INC-2026-1217-KONAMI-STYLE](global/INC-2026-1217-KONAMI-STYLE_EN.md) |  |
| 12.17 | Ikais (이카이스) (language learning platform MYPOOL) | Domestic | Low (inferred) | Direct web/API attack | [INC-2026-1217-MYPOOL](Korea/INC-2026-1217-MYPOOL_EN.md) |  |
| 12.17 | Fanbox (팬박스) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1217-FANBOX](Korea/INC-2026-1217-FANBOX_EN.md) |  |
| 12.17 | Nimblebites (님블바이츠; Super-B) | Domestic Game | Unknown | Direct web/API attack (inferred) | [INC-2026-1217-NIMBLEBITES-SUPERB](Korea/INC-2026-1217-NIMBLEBITES-SUPERB_EN.md) |  |
| 12.17 | Fastview (패스트뷰; content distribution platform Viewus) | Domestic | Unknown | Undisclosed | [INC-2026-1217-FASTVIEW-VIEWUS](Korea/INC-2026-1217-FASTVIEW-VIEWUS_EN.md) |  |
| 12.17 | Mathpresso (매스프레소; AI learning app QANDA) | Domestic | Low | Direct web/API attack | [INC-2026-1217-MATHPRESSO-QANDA](Korea/INC-2026-1217-MATHPRESSO-QANDA_EN.md) |  |
| 12.17 | Tmoney Mobility (티머니모빌리티; PG admin web) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1217-TMONEY-MOBILITY](Korea/INC-2026-1217-TMONEY-MOBILITY_EN.md) |  |
| 12.17 | SC First Bank (SC제일은행; internet banking add-on service) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1217-SC-FIRST-BANK](Korea/INC-2026-1217-SC-FIRST-BANK_EN.md) |  |
| 12.17 | Woori Bank (우리은행; partner service application system) | Domestic | Unknown | Undisclosed | [INC-2026-1217-WOORI-BANK](Korea/INC-2026-1217-WOORI-BANK_EN.md) |  |
| 12.17 | Kyobo Book Centre (교보문고; outsourced society website service, Korean Archaeological Society and others) | Domestic | Medium | Via vendor/cloud | [INC-2026-1217-KYOBO-SCHOLAR](Korea/INC-2026-1217-KYOBO-SCHOLAR_EN.md) |  |
| 12.16 | DLT Partners (디엘티파트너스) (couple app Between) | Domestic | Unknown | Undisclosed | [INC-2026-1216-BETWEEN](Korea/INC-2026-1216-BETWEEN_EN.md) |  |
| 12.16 | Xinics (자이닉스) (content management system, PUTS e-classroom) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1216-XINICS-CMS](Korea/INC-2026-1216-XINICS-CMS_EN.md) |  |
| 12.16 | GetSmart (겟스마트; corporate training platform admin site) | Domestic | Medium | Via vendor/cloud | [INC-2026-1216-GETSMART](Korea/INC-2026-1216-GETSMART_EN.md) |  |
| 12.16 | Smilegate (스마일게이트) | Domestic Game | Unknown | Undisclosed | [INC-2026-1216-SMILEGATE](Korea/INC-2026-1216-SMILEGATE_EN.md) |  |
| 12.15 | Snow Peak Korea (스노우피크코리아; Japanese headquarters membership system GMP) | Domestic | Unknown | Via vendor/cloud | [INC-2026-1215-SNOWPEAK-KOREA](Korea/INC-2026-1215-SNOWPEAK-KOREA_EN.md) |  |
| 12.15 | Artbox (아트박스; online mall Poom) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1215-ARTBOX-POOM](Korea/INC-2026-1215-ARTBOX-POOM_EN.md) |  |
| 12.15 | Nonghyup Mall (농협몰; NH싱씽몰) | Domestic | Unknown | Undisclosed | [INC-2026-1215-NH-MALL](Korea/INC-2026-1215-NH-MALL_EN.md) |  |
| 12.14 | Ministry of Justice (법무부; Korea Electronic Travel Authorization K-ETA) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1214-MOJ-KETA](Korea/INC-2026-1214-MOJ-KETA_EN.md) |  |
| 12.14 | Healience Sunmaeul (힐리언스 선마을; ERP system) | Domestic | Unknown | Undisclosed | [INC-2026-1214-HEALIENCE](Korea/INC-2026-1214-HEALIENCE_EN.md) |  |
| 12.14 | Hanmi Pharmaceutical Group (한미약품그룹; Hanmi Pharm, Hanmi Science, Onlinepharm) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1214-HANMI-PHARM](Korea/INC-2026-1214-HANMI-PHARM_EN.md) |  |
| 12.14 | Bon Group (본그룹; Bonjuk, Bon Dosirak) | Domestic | Unknown | Undisclosed | [INC-2026-1214-BON-GROUP](Korea/INC-2026-1214-BON-GROUP_EN.md) |  |
| 12.14 | KODIT, Nausnet, Gwangan E&C (신보·나우스넷·광안이앤씨; 3 related parties) | Domestic | Unknown | Undisclosed | [INC-2026-1214-SHINBO-AFFILIATES](Korea/INC-2026-1214-SHINBO-AFFILIATES_EN.md) |  |
| 12.13 | Aimbilab (에임비랩; feed management platform MyFeed) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1213-AIMBLAB-MYFEED](Korea/INC-2026-1213-AIMBLAB-MYFEED_EN.md) |  |
| 12.13 | Press Arbitration Commission (언론중재위원회) | Domestic | Low | Direct web/API attack | [INC-2026-1213-PRESS-ARBITRATION](Korea/INC-2026-1213-PRESS-ARBITRATION_EN.md) |  |
| 12.13 | NICE Information & Telecommunication (나이스정보통신; VAN company) | Domestic | Unknown | Undisclosed | [INC-2026-1213-NICE-INFO](Korea/INC-2026-1213-NICE-INFO_EN.md) |  |
| 12.12 | Nestlé Korea (네슬레코리아) (headquarters systems) | Domestic | Unknown | Undisclosed | [INC-2026-1212-NESTLE-KOREA](Korea/INC-2026-1212-NESTLE-KOREA_EN.md) |  |
| 12.12 | Woongjin Thinkbig (웅진씽크빅; Smart All) | Domestic | Medium | Use of accounts/keys | [INC-2026-1212-WOONGJIN-THINKBIG](Korea/INC-2026-1212-WOONGJIN-THINKBIG_EN.md) |  |
| 12.12 | Pulmuone (풀무원; Shop Pulmuone) | Domestic | Unknown | Undisclosed | [INC-2026-1212-PULMUONE](Korea/INC-2026-1212-PULMUONE_EN.md) |  |
| 12.12 | Incheon International Airport Security (인천국제공항보안; Douzone Bizon cloud ERP) | Domestic | Medium | Via vendor/cloud | [INC-2026-1212-IIAC-SECURITY](Korea/INC-2026-1212-IIAC-SECURITY_EN.md) |  |
| 12.12 | Air Premia (에어프레미아; Mixpanel) | Domestic | Medium | Via vendor/cloud | [INC-2026-1212-AIR-PREMIA-MIXPANEL](Korea/INC-2026-1212-AIR-PREMIA-MIXPANEL_EN.md) |  |
| 12.11 | Samsung Electronics (삼성전자; cloud work system) | Domestic | Medium | Via vendor/cloud | [INC-2026-1211-SAMSUNG-CLOUD](Korea/INC-2026-1211-SAMSUNG-CLOUD_EN.md) |  |
| 12.11 | Korea Securities Depository (한국예탁결제원) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1211-KSD](Korea/INC-2026-1211-KSD_EN.md) |  |
| 12.11 | Kia (기아; Kia Shop) | Domestic | Medium | Via vendor/cloud | [INC-2026-1211-KIA-SHOP](Korea/INC-2026-1211-KIA-SHOP_EN.md) |  |
| 12.11 | Jeju City Gas (제주도시가스; information system) | Domestic | Unknown | Undisclosed | [INC-2026-1211-JEJU-CITYGAS](Korea/INC-2026-1211-JEJU-CITYGAS_EN.md) |  |
| 12.11 | Incross (인크로스; SKT T-Deal outsourced) | Domestic | Medium | Via vendor/cloud | [INC-2026-1211-INCROSS](Korea/INC-2026-1211-INCROSS_EN.md) |  |
| 12.11 | Global Financial Sales (글로벌금융판매; sales support system Webgoms) | Domestic | Low | Direct web/API attack | [INC-2026-1211-GLOBAL-FIN-SALES](Korea/INC-2026-1211-GLOBAL-FIN-SALES_EN.md) |  |
| 12.11 | Gangnam Unni (강남언니; additional leak) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1211-GANGNAM-UNNI](Korea/INC-2026-1211-GANGNAM-UNNI_EN.md) |  |
| 12.11 | Fenris Creations (EVE Online, Iceland) | Overseas Game Company | Low | Use of accounts/keys | [INC-2026-1211-FENRIS-EVE-ONLINE](global/INC-2026-1211-FENRIS-EVE-ONLINE_EN.md) |  |
| 12.11 | 40 electronic financial business operators and P2P lenders (전자금융업자·온투업자) | Domestic | Medium | Use of accounts/keys | [INC-2026-1211-EFIN-P2P-40](Korea/INC-2026-1211-EFIN-P2P-40_EN.md) |  |
| 12.11 | BGF Retail (BGF리테일; CU customer service system) | Domestic | Unknown | Undisclosed | [INC-2026-1211-BGF-CU-CS](Korea/INC-2026-1211-BGF-CU-CS_EN.md) |  |
| 12.10 | VoyagerX (보이저엑스; handwriting font service Onglyph) | Domestic | Unknown | Undisclosed | [INC-2026-1210-VOYAGERX-OWNGLYPH](Korea/INC-2026-1210-VOYAGERX-OWNGLYPH_EN.md) |  |
| 12.10 | Soongsil University (숭실대학교) | Domestic | Medium | Via vendor/cloud | [INC-2026-1210-SOONGSIL-UNIV](Korea/INC-2026-1210-SOONGSIL-UNIV_EN.md) |  |
| 12.10 | National Court Administration (법원행정처; judicial information disclosure portal case-law search) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1210-SCOURT-PORTAL](Korea/INC-2026-1210-SCOURT-PORTAL_EN.md) |  |
| 12.10 | Samsung Fire & Marine Insurance (삼성화재; employee VDI) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-1210-SAMSUNG-FIRE-VDI](Korea/INC-2026-1210-SAMSUNG-FIRE-VDI_EN.md) |  |
| 12.10 | Quantified ESG (퀀티파이드이에스지; ESG report writing service) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1210-QESG](Korea/INC-2026-1210-QESG_EN.md) |  |
| 12.10 | Lotte ON (롯데온) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1210-LOTTE-ON](Korea/INC-2026-1210-LOTTE-ON_EN.md) | [View](deep/INC-2026-1210-LOTTE-ON_DEEP_EN.md) |
| 12.10 | Isu System (이수시스템; recruiting solution) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1210-ISU-SYSTEM-RECRUIT](Korea/INC-2026-1210-ISU-SYSTEM-RECRUIT_EN.md) |  |
| 12.10 | i-Scream Media (아이스크림미디어; education platform i-Scream S) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1210-ICECREAM-MEDIA](Korea/INC-2026-1210-ICECREAM-MEDIA_EN.md) |  |
| 12.10 | Cygames (5 titles incl. Umamusume, Japan) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-1210-CYGAMES](global/INC-2026-1210-CYGAMES_EN.md) |  |
| 12.10 | Coway (코웨이) | Domestic | Low | Direct web/API attack | [INC-2026-1210-COWAY](Korea/INC-2026-1210-COWAY_EN.md) |  |
| 12.10 | Seoul National University of Science and Technology (서울과학기술대학교; integrated information system for faculty and staff) | Domestic | Unknown | Undisclosed | [INC-2026-1210-SEOULTECH](Korea/INC-2026-1210-SEOULTECH_EN.md) |  |
| 12.09 | Sono Station (소노스테이션) (funeral-service membership, I'm Ready Mall) | Domestic | Unknown | Undisclosed | [INC-2026-1209-SONO-STATION](Korea/INC-2026-1209-SONO-STATION_EN.md) |  |
| 12.09 | Woongjin Preedlife (웅진프리드라이프; information system) | Domestic | Unknown | Undisclosed | [INC-2026-1209-WOONGJIN-PREEDLIFE](Korea/INC-2026-1209-WOONGJIN-PREEDLIFE_EN.md) |  |
| 12.09 | SOOP (SOOP Store / 숲토어) | Domestic Game | Low | Direct web/API attack | [INC-2026-1209-SOOP](Korea/INC-2026-1209-SOOP_EN.md) | [View](deep/INC-2026-1209-SOOP_DEEP_EN.md) |
| 12.09 | Seoul Integrated Health Promotion Program Support Group (서울시 통합건강증진사업지원단; website) | Domestic | Medium(inferred) | Use of accounts/keys | [INC-2026-1209-SEOUL-HEALTH-SUPPORT](Korea/INC-2026-1209-SEOUL-HEALTH-SUPPORT_EN.md) |  |
| 12.09 | Link (링크; LYNK POS solution) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1209-LYNK-POS](Korea/INC-2026-1209-LYNK-POS_EN.md) |  |
| 12.09 | Far East University (극동대학교; student competency development system) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1209-KDU-UNIV](Korea/INC-2026-1209-KDU-UNIV_EN.md) |  |
| 12.09 | Emro (엠로; Emro Cloud operations portal) | Domestic | Low | Direct web/API attack | [INC-2026-1209-EMRO-CLOUD](Korea/INC-2026-1209-EMRO-CLOUD_EN.md) |  |
| 12.08 | Toomics (투믹스; internal work service) | Domestic | Unknown | Undisclosed | [INC-2026-1208-TOOMICS-SRC](Korea/INC-2026-1208-TOOMICS-SRC_EN.md) |  |
| 12.08 | NHN Payco (NHN페이코; NHN Cloud) | Domestic | High(inferred) | Via vendor/cloud | [INC-2026-1208-NHN-PAYCO](Korea/INC-2026-1208-NHN-PAYCO_EN.md) |  |
| 12.08 | Meatbox Global (미트박스글로벌; Meatbox) | Domestic | Unknown | Undisclosed | [INC-2026-1208-MEATBOX](Korea/INC-2026-1208-MEATBOX_EN.md) |  |
| 12.08 | Jeompoline (점포라인; commercial property and store trading platform) | Domestic | Unknown | Undisclosed | [INC-2026-1208-JUMPOLINE](Korea/INC-2026-1208-JUMPOLINE_EN.md) |  |
| 12.08 | Hyundai Card (현대카드) | Domestic | Low | Direct web/API attack | [INC-2026-1208-HYUNDAI-CARD](Korea/INC-2026-1208-HYUNDAI-CARD_EN.md) | [View](deep/INC-2026-1208-HYUNDAI-CARD_DEEP_EN.md) |
| 12.08 | 136 medical institutions | Domestic | Medium | Via vendor/cloud | [INC-2026-1208-HOSPITALS-136](Korea/INC-2026-1208-HOSPITALS-136_EN.md) |  |
| 12.07 | LF (LF Mall) | Domestic | Unknown | Undisclosed | [INC-2026-1207-LF-MALL](Korea/INC-2026-1207-LF-MALL_EN.md) |  |
| 12.07 | Legoland Korea Resort (레고랜드 코리아 리조트) | Domestic | Medium | Via vendor/cloud | [INC-2026-1207-LEGOLAND-KOREA](Korea/INC-2026-1207-LEGOLAND-KOREA_EN.md) |  |
| 12.07 | Korea Science Academy of KAIST (한국과학영재학교; academic system and campus messenger) | Domestic | Low | Direct web/API attack | [INC-2026-1207-KSA-ACADEMIC](Korea/INC-2026-1207-KSA-ACADEMIC_EN.md) |  |
| 12.07 | Haevichi Hotels & Resorts (해비치호텔앤드리조트; work system) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1207-HAEVICHI](Korea/INC-2026-1207-HAEVICHI_EN.md) |  |
| 12.07 | Happy ICT (행복ICT; Sejong Local Food outsourced) | Domestic | Medium(inferred) | Via vendor/cloud | [INC-2026-1207-HAENGBOK-ICT](Korea/INC-2026-1207-HAENGBOK-ICT_EN.md) |  |
| 12.07 | Daewoong Group (대웅그룹) | Domestic | Unknown | Undisclosed | [INC-2026-1207-DAEWOONG](Korea/INC-2026-1207-DAEWOONG_EN.md) |  |
| 12.07 | Busan Facilities Corporation (부산시설공단; legacy parking information system for public parking lots) | Domestic | Unknown | Undisclosed | [INC-2026-1207-BUSAN-BISCO-PARKING](Korea/INC-2026-1207-BUSAN-BISCO-PARKING_EN.md) |  |
| 12.06 | Public Prosecution Office (공소청; employee welfare site) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1206-PROSECUTION-SERVICE](Korea/INC-2026-1206-PROSECUTION-SERVICE_EN.md) |  |
| 12.06 | LG Energy Solution (LG에너지솔루션) | Domestic | Unknown | Via vendor/cloud (inferred) | [INC-2026-1206-LG-ENERGY-SOLUTION](Korea/INC-2026-1206-LG-ENERGY-SOLUTION_EN.md) |  |
| 12.05 | KCC (customer order system Smart Partner) | Domestic | Unknown | Undisclosed | [INC-2026-1205-KCC-SMARTPARTNER](Korea/INC-2026-1205-KCC-SMARTPARTNER_EN.md) |  |
| 12.05 | Chonnam National University Hwasun Hospital (화순전남대학교병원; internal network) | Domestic | Unknown | Undisclosed | [INC-2026-1205-HWASUN-CNUH](Korea/INC-2026-1205-HWASUN-CNUH_EN.md) |  |
| 12.05 | Freetelecom (프리텔레콤; MVNO Freet) | Domestic | Unknown | Undisclosed | [INC-2026-1205-FREETELECOM](Korea/INC-2026-1205-FREETELECOM_EN.md) |  |
| 12.05 | Danal Entertainment (다날엔터테인먼트; music distribution platform Aurora) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1205-DANAL-AURORA](Korea/INC-2026-1205-DANAL-AURORA_EN.md) |  |
| 12.05 | 11st (11번가) | Domestic | Unknown | Undisclosed | [INC-2026-1205-11ST](Korea/INC-2026-1205-11ST_EN.md) |  |
| 12.04 | Dain (다인; counseling platform Trost) | Domestic | Unknown | Undisclosed | [INC-2026-1204-TROST](Korea/INC-2026-1204-TROST_EN.md) |  |
| 12.04 | Toomics (webtoon service) | Domestic | Unknown | Undisclosed | [INC-2026-1204-TOOMICS-OUTAGE](Korea/INC-2026-1204-TOOMICS-OUTAGE_EN.md) |  |
| 12.04 | Stairs Crusher Club (계단뿌셔클럽; accessibility information app for people with limited mobility) | Domestic | Unknown | Undisclosed | [INC-2026-1204-STAIRCRUSHER-CLUB](Korea/INC-2026-1204-STAIRCRUSHER-CLUB_EN.md) |  |
| 12.04 | Pyungkang Cheil Church (평강제일교회; outsourced church membership and offering system vendor) | Domestic | Medium | Via vendor/cloud | [INC-2026-1204-PYEONGGANG-VENDOR](Korea/INC-2026-1204-PYEONGGANG-VENDOR_EN.md) |  |
| 12.04 | OmniConnect (옴니커넥트; Mindgaze psychometrics platform) | Domestic | Unknown | Undisclosed | [INC-2026-1204-OMNICONNECT](Korea/INC-2026-1204-OMNICONNECT_EN.md) |  |
| 12.04 | Korea Nanotechnology Research Society (나노기술연구협의회; website) | Domestic | Low | Direct web/API attack | [INC-2026-1204-NANO-TECH-COUNCIL](Korea/INC-2026-1204-NANO-TECH-COUNCIL_EN.md) |  |
| 12.04 | Moneybox Remit (머니박스레밋; small-amount overseas remittance) | Domestic | Unknown | Undisclosed | [INC-2026-1204-MONEYBOX-REMIT](Korea/INC-2026-1204-MONEYBOX-REMIT_EN.md) |  |
| 12.04 | Jeolse Robot (절세로봇; tax management service operations server) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1204-JEOLSE-ROBOT](Korea/INC-2026-1204-JEOLSE-ROBOT_EN.md) |  |
| 12.04 | Hyosung FMS (효성에프엠에스; automatic transfer and electronic payment system) | Domestic | Low | Use of accounts/keys | [INC-2026-1204-HYOSUNG-FMS](Korea/INC-2026-1204-HYOSUNG-FMS_EN.md) |  |
| 12.04 | Great Books (그레이트북스) | Domestic | Unknown | Undisclosed | [INC-2026-1204-GREATBOOKS](Korea/INC-2026-1204-GREATBOOKS_EN.md) |  |
| 12.04 | Busan Design Promotion Agency (부산디자인진흥원; Asia Design Platform) | Domestic | Unknown | Undisclosed | [INC-2026-1204-BUSAN-DESIGN](Korea/INC-2026-1204-BUSAN-DESIGN_EN.md) |  |
| 12.03 | Simon Global Insurance Brokerage (사이먼글로벌보험중개; group accident insurance app) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1203-SIMON-GLOBAL-INS](Korea/INC-2026-1203-SIMON-GLOBAL-INS_EN.md) |  |
| 12.03 | Saltware (솔트웨어; FitCloud) | Domestic | Medium | Use of accounts/keys | [INC-2026-1203-SALTWARE](Korea/INC-2026-1203-SALTWARE_EN.md) |  |
| 12.03 | Lezhin Comics (레진코믹스) | Domestic | Low(inferred) | Undisclosed | [INC-2026-1203-LEZHIN](Korea/INC-2026-1203-LEZHIN_EN.md) | [View](deep/INC-2026-1203-LEZHIN_DEEP_EN.md) |
| 12.03 | Korea Development Bank (한국산업은행) | Domestic | Low | Direct web/API attack | [INC-2026-1203-KDB](Korea/INC-2026-1203-KDB_EN.md) |  |
| 12.03 | Joongang Cheonggwa (중앙청과; work system and website members) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-1203-JOONGANG-CHUNGGWA](Korea/INC-2026-1203-JOONGANG-CHUNGGWA_EN.md) |  |
| 12.03 | Golfzon County (골프존카운티; golf course reservation server) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1203-GOLFZON-COUNTY](Korea/INC-2026-1203-GOLFZON-COUNTY_EN.md) |  |
| 12.03 | Cashwalk (캐시워크) | Domestic | Low | Use of accounts/keys | [INC-2026-1203-CASHWALK](Korea/INC-2026-1203-CASHWALK_EN.md) |  |
| 12.03 | Avalon Education (아발론교육; website) | Domestic | Unknown | Undisclosed | [INC-2026-1203-AVALON-EDU](Korea/INC-2026-1203-AVALON-EDU_EN.md) |  |
| 12.03 | AIRS Medical (에어스메디컬) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-1203-AIRS-MEDICAL](Korea/INC-2026-1203-AIRS-MEDICAL_EN.md) |  |
| 12.02 | T'order (티오더) | Domestic | Unknown | Undisclosed | [INC-2026-1202-TORDER](Korea/INC-2026-1202-TORDER_EN.md) |  |
| 12.02 | Spectra (스펙트라; enterprise customer service solution and subscription service) | Domestic | Unknown | Undisclosed | [INC-2026-1202-SPECTRA](Korea/INC-2026-1202-SPECTRA_EN.md) |  |
| 12.02 | OpsNow (옵스나우; cloud cost management platform) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-1202-OPSNOW](Korea/INC-2026-1202-OPSNOW_EN.md) |  |
| 12.02 | Keimyung University (계명대학교; academic mobile server) | Domestic | Unknown | Undisclosed | [INC-2026-1202-KEIMYUNG-UNIV](Korea/INC-2026-1202-KEIMYUNG-UNIV_EN.md) |  |
| 12.02 | Barunn Company (바른컴퍼니; Letter B Comma mobile wedding invitations) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1202-BARUNSON-LETTERB](Korea/INC-2026-1202-BARUNSON-LETTERB_EN.md) |  |
| 12.01 | Publog (퍼블로그; photo printing and photobook service) | Domestic | Unknown | Undisclosed | [INC-2026-1201-PUBLOG](Korea/INC-2026-1201-PUBLOG_EN.md) |  |
| 12.01 | Paysoft (페이소프트; recurring billing and donation management service) | Domestic | Low | Direct web/API attack | [INC-2026-1201-PAYSOFT](Korea/INC-2026-1201-PAYSOFT_EN.md) |  |
| 12.01 | NH Investment & Securities (NH투자증권) | Domestic | Unknown | Undisclosed | [INC-2026-1201-NH-INVEST-SEC](Korea/INC-2026-1201-NH-INVEST-SEC_EN.md) |  |
| 12.01 | NC Dinos (NC다이노스) | Domestic Game | Low | Use of accounts/keys | [INC-2026-1201-NC-DINOS](Korea/INC-2026-1201-NC-DINOS_EN.md) |  |
| 12.01 | Kakao VX (카카오브이엑스; VX Mall) | Domestic | Unknown | Undisclosed | [INC-2026-1201-KAKAOVX-VXMALL](Korea/INC-2026-1201-KAKAOVX-VXMALL_EN.md) |  |
| 12.01 | Hanwha Life (한화생명; direct website) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1201-HANWHA-LIFE](Korea/INC-2026-1201-HANWHA-LIFE_EN.md) |  |
| 12.01 | Linkhub (링크허브; dating app Amanda) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1201-AMANDA](Korea/INC-2026-1201-AMANDA_EN.md) |  |
| 11.30 | Sangsangin Plus Savings Bank (상상인플러스저축은행) (mobile e-approval system) | Domestic | Unknown | Undisclosed | [INC-2026-1130-SANGSANGIN-PLUS-SB](Korea/INC-2026-1130-SANGSANGIN-PLUS-SB_EN.md) |  |
| 11.30 | Min Byoung-chul Education Group (민병철교육그룹; phone and video English Min Byoung-chul Uphone) | Domestic | Unknown | Undisclosed | [INC-2026-1130-UPHONE](Korea/INC-2026-1130-UPHONE_EN.md) |  |
| 11.30 | KT Skylife (KT스카이라이프) | Domestic | Unknown | Undisclosed | [INC-2026-1130-KT-SKYLIFE](Korea/INC-2026-1130-KT-SKYLIFE_EN.md) |  |
| 11.30 | Korea Financial Investment Association (금융투자협회; member firm work management system) | Domestic | Unknown | Undisclosed | [INC-2026-1130-KOFIA](Korea/INC-2026-1130-KOFIA_EN.md) |  |
| 11.30 | Jeju Bank (제주은행) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1130-JEJU-BANK](Korea/INC-2026-1130-JEJU-BANK_EN.md) |  |
| 11.30 | FnGuide (에프앤가이드; WiseReport, QuantiWise and other web services) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1130-FNGUIDE](Korea/INC-2026-1130-FNGUIDE_EN.md) |  |
| 11.29 | Nanum and Nanum (나눔과나눔) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1129-NANUM](Korea/INC-2026-1129-NANUM_EN.md) |  |
| 11.29 | Boram Sangjo Leaders (보람상조리더스; work system) | Domestic | Unknown | Undisclosed | [INC-2026-1129-BORAM-LEADERS](Korea/INC-2026-1129-BORAM-LEADERS_EN.md) |  |
| 11.28 | Sunchang County (순창군; county library book management system) | Domestic | Unknown | Undisclosed | [INC-2026-1128-SUNCHANG-LIBRARY](Korea/INC-2026-1128-SUNCHANG-LIBRARY_EN.md) |  |
| 11.28 | Pyungkang Cheil Church (member information and sermon archive server) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1128-PYEONGGANG-CHURCH](Korea/INC-2026-1128-PYEONGGANG-CHURCH_EN.md) |  |
| 11.28 | Naonow (나오나우; children's video English operations system) | Domestic | Unknown | Undisclosed | [INC-2026-1128-NAONOW](Korea/INC-2026-1128-NAONOW_EN.md) |  |
| 11.28 | MP Solutions (엠피솔루션스; Mangopay billing service) | Domestic | Low | Direct web/API attack | [INC-2026-1128-MANGOPAY](Korea/INC-2026-1128-MANGOPAY_EN.md) |  |
| 11.28 | Jagex (RuneScape, UK) | Overseas Game Company | Unknown | Undisclosed | [INC-2026-1128-JAGEX](global/INC-2026-1128-JAGEX_EN.md) |  |
| 11.28 | E9Pay (이나인페이; small-amount overseas remittance and payment agency) | Domestic | Unknown | Undisclosed | [INC-2026-1128-E9PAY](Korea/INC-2026-1128-E9PAY_EN.md) |  |
| 11.28 | Davos Hospital (다보스병원; website and employee servers) | Domestic | Unknown | Undisclosed | [INC-2026-1128-DAVOS-HOSPITAL](Korea/INC-2026-1128-DAVOS-HOSPITAL_EN.md) |  |
| 11.27 | eBroadcasting (이브로드캐스팅; Sampro TV app, 2nd) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1127-SAMPRO-TV-2](Korea/INC-2026-1127-SAMPRO-TV-2_EN.md) |  |
| 11.27 | NHN Waplat (NHN와플랫) | Domestic | Low | Direct web/API attack | [INC-2026-1127-NHN-WAPLAT](Korea/INC-2026-1127-NHN-WAPLAT_EN.md) |  |
| 11.27 | Minda (민다; Korean guesthouse and tour booking platform) | Domestic | Unknown | Undisclosed | [INC-2026-1127-MINDA](Korea/INC-2026-1127-MINDA_EN.md) |  |
| 11.27 | Korea Exchange (한국거래소; KIND) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1127-KRX-KIND](Korea/INC-2026-1127-KRX-KIND_EN.md) |  |
| 11.27 | Korean Library Association (한국도서관협회; website members) | Domestic | Unknown | Undisclosed | [INC-2026-1127-KOREA-LIB-ASSOC](Korea/INC-2026-1127-KOREA-LIB-ASSOC_EN.md) |  |
| 11.27 | Jeonbuk Bank (전북은행) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1127-JB-BANK](Korea/INC-2026-1127-JB-BANK_EN.md) |  |
| 11.27 | Goodoc (굿닥) | Domestic | Low | Direct web/API attack | [INC-2026-1127-GOODOC](Korea/INC-2026-1127-GOODOC_EN.md) |  |
| 11.27 | Korea Post (우정사업본부; Internet Post Office) | Domestic | Low | Direct web/API attack | [INC-2026-1127-EPOST](Korea/INC-2026-1127-EPOST_EN.md) | [View](deep/INC-2026-1127-EPOST_DEEP_EN.md) |
| 11.26 | TheBackend (뒤끝; game server BaaS) | Domestic Game | Low | Direct web/API attack | [INC-2026-1126-THEBACKEND](Korea/INC-2026-1126-THEBACKEND_EN.md) |  |
| 11.26 | Sh Suhyup Bank (Sh수협은행; website personal information lookup service) | Domestic | Low | Direct web/API attack | [INC-2026-1126-SUHYUP-BANK](Korea/INC-2026-1126-SUHYUP-BANK_EN.md) |  |
| 11.26 | CJ Olive Young (CJ올리브영) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-1126-OLIVE-YOUNG](Korea/INC-2026-1126-OLIVE-YOUNG_EN.md) |  |
| 11.26 | Hotel Story (호텔스토리; accommodation reservation management and booking engine) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1126-HOTELSTORY-2ND](Korea/INC-2026-1126-HOTELSTORY-2ND_EN.md) |  |
| 11.26 | GoGoVan Korea (고고밴코리아; corporate logistics platform GoGoX) | Domestic | Low | Direct web/API attack | [INC-2026-1126-GOGOX](Korea/INC-2026-1126-GOGOX_EN.md) |  |
| 11.26 | Dong-A University (동아대학교; library e-book system) | Domestic | Unknown | Undisclosed | [INC-2026-1126-DONGA-UNIV-EBOOK](Korea/INC-2026-1126-DONGA-UNIV-EBOOK_EN.md) |  |
| 11.26 | Connectwave (커넥트웨이브; Danawa) | Domestic | Unknown | Undisclosed | [INC-2026-1126-DANAWA](Korea/INC-2026-1126-DANAWA_EN.md) |  |
| 11.26 | Cyberstep (Toreba, Japan) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-1126-CYBERSTEP-TOREBA](global/INC-2026-1126-CYBERSTEP-TOREBA_EN.md) |  |
| 11.26 | AsYS (Ci-en, Japan) | Overseas Game Company | Low | Direct web/API attack | [INC-2026-1126-ASYS-CIEN](global/INC-2026-1126-ASYS-CIEN_EN.md) |  |
| 11.25 | Spatial Information Industry Promotion Agency (공간정보산업진흥원; website training applications and consulting intake) | Domestic | Unknown | Undisclosed | [INC-2026-1125-SPATIAL-INFO-AGENCY](Korea/INC-2026-1125-SPATIAL-INFO-AGENCY_EN.md) |  |
| 11.25 | Softon Entertainment (소프톤엔터테인먼트; Dark Eden) | Domestic Game | Low | Direct web/API attack | [INC-2026-1125-SOFTON-DARKEDEN](Korea/INC-2026-1125-SOFTON-DARKEDEN_EN.md) |  |
| 11.25 | Pamtek (팸텍; work system server) | Domestic | Unknown | Undisclosed | [INC-2026-1125-PAMTEK](Korea/INC-2026-1125-PAMTEK_EN.md) |  |
| 11.25 | Korea Productivity Center (한국생산성본부; Edutech Center online training site) | Domestic | Low | Direct web/API attack | [INC-2026-1125-KPC-EDUTECH](Korea/INC-2026-1125-KPC-EDUTECH_EN.md) |  |
| 11.25 | DHL Korea (DHL코리아; headquarters training management system CIS portal) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-1125-DHL-KOREA-CIS](Korea/INC-2026-1125-DHL-KOREA-CIS_EN.md) |  |
| 11.24 | TokenPost (토큰포스트; virtual asset media website) | Domestic | Medium(inferred) | Use of accounts/keys | [INC-2026-1124-TOKENPOST](Korea/INC-2026-1124-TOKENPOST_EN.md) |  |
| 11.24 | Sunchon National University (국립순천대학교; legacy Hyangnimtong system) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1124-SUNCHON-UNIV](Korea/INC-2026-1124-SUNCHON-UNIV_EN.md) |  |
| 11.24 | NHN KCP | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1124-NHN-KCP](Korea/INC-2026-1124-NHN-KCP_EN.md) |  |
| 11.24 | Korea Investment Savings Bank (한국투자저축은행; mobile website) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1124-KOREAINV-SAVINGS](Korea/INC-2026-1124-KOREAINV-SAVINGS_EN.md) |  |
| 11.24 | eMoney (이머니; stock information service X1) | Domestic | Medium | Use of accounts/keys | [INC-2026-1124-EMONEY-XONE](Korea/INC-2026-1124-EMONEY-XONE_EN.md) |  |
| 11.23 | Korea Information & Communications (한국정보통신; KICC) | Domestic | Unknown | Undisclosed | [INC-2026-1123-KICC](Korea/INC-2026-1123-KICC_EN.md) |  |
| 11.23 | Seoul Metropolitan Office of Education Jeongdok Library (서울시교육청 정독도서관; website user satisfaction survey) | Domestic | Low | Direct web/API attack | [INC-2026-1123-JEONGDOK-LIBRARY](Korea/INC-2026-1123-JEONGDOK-LIBRARY_EN.md) |  |
| 11.23 | HD Hyundai Robotics (HD현대로보틱스; official website members) | Domestic | Unknown | Undisclosed | [INC-2026-1123-HD-HYUNDAI-ROBOTICS](Korea/INC-2026-1123-HD-HYUNDAI-ROBOTICS_EN.md) |  |
| 11.22 | Hankan (한칸) (event equipment rental platform) | Domestic | Low | Direct web/API attack | [INC-2026-1122-HANKAN](Korea/INC-2026-1122-HANKAN_EN.md) |  |
| 11.21 | Wink Company (윙크컴퍼니; lens app Wink and Hapa Kristin website) | Domestic | Low | Direct web/API attack | [INC-2026-1121-WINK-COMPANY](Korea/INC-2026-1121-WINK-COMPANY_EN.md) |  |
| 11.21 | Samsung Securities (삼성증권) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1121-SAMSUNG-SECURITIES](Korea/INC-2026-1121-SAMSUNG-SECURITIES_EN.md) |  |
| 11.21 | KIS Information & Communication (KIS정보통신) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1121-KIS-INFO](Korea/INC-2026-1121-KIS-INFO_EN.md) |  |
| 11.20 | Welcome Payments (웰컴페이먼츠; PG merchant admin page) | Domestic | Unknown | Undisclosed | [INC-2026-1120-WELCOME-PAYMENTS](Korea/INC-2026-1120-WELCOME-PAYMENTS_EN.md) |  |
| 11.20 | Kurly (컬리; work system, Kurly Curator) | Domestic | Medium | Use of accounts/keys | [INC-2026-1120-KURLY](Korea/INC-2026-1120-KURLY_EN.md) |  |
| 11.20 | Korea Electric Power Corporation (한국전력) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1120-KEPCO](Korea/INC-2026-1120-KEPCO_EN.md) |  |
| 11.20 | Black Diamond Korea (블랙다이아몬드 코리아; outsourced order and shipping ERP) | Domestic | Medium | Via vendor/cloud | [INC-2026-1120-BLACKDIAMOND-KR](Korea/INC-2026-1120-BLACKDIAMOND-KR_EN.md) |  |
| 11.20 | AMC Insurance Brokerage (에이엠씨손해보험중개; insurance claim app AMC air) | Domestic | Unknown | Undisclosed | [INC-2026-1120-AMC-INSURANCE](Korea/INC-2026-1120-AMC-INSURANCE_EN.md) |  |
| 11.19 | POSTECH (포항공과대학교; research equipment support portal, IT service portal, university integrated portal) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1119-POSTECH](Korea/INC-2026-1119-POSTECH_EN.md) |  |
| 11.19 | Hana Savings Bank (하나저축은행; mobile web customer re-verification system) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1119-HANA-SAVINGS](Korea/INC-2026-1119-HANA-SAVINGS_EN.md) |  |
| 11.19 | Caring (케어링; internal data lookup tool) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1119-CARING](Korea/INC-2026-1119-CARING_EN.md) |  |
| 11.18 | Korea Scientists & Engineers Mutual-aid Association (과학기술인공제회) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1118-SEMA](Korea/INC-2026-1118-SEMA_EN.md) |  |
| 11.18 | Pai Chai University (배재대학교; LMS, academic system, groupware) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1118-PAICHAI-UNIV](Korea/INC-2026-1118-PAICHAI-UNIV_EN.md) |  |
| 11.18 | KG Eduone (KG에듀원; savings bank training management site) | Domestic | Unknown | Undisclosed | [INC-2026-1118-KG-EDUONE](Korea/INC-2026-1118-KG-EDUONE_EN.md) |  |
| 11.18 | Jeonju University (전주대학교; online liberal arts education service AHA) | Domestic | Unknown | Undisclosed | [INC-2026-1118-JEONJU-UNIV](Korea/INC-2026-1118-JEONJU-UNIV_EN.md) |  |
| 11.18 | Jeonbuk State Office of Education (전북특별자치도교육청; school bus management system) | Domestic | Unknown | Undisclosed | [INC-2026-1118-JBE-SCHOOLBUS](Korea/INC-2026-1118-JBE-SCHOOLBUS_EN.md) |  |
| 11.18 | CJ Logistics (CJ대한통운; O-NE chatbot) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1118-CJ-LOGISTICS-ONE](Korea/INC-2026-1118-CJ-LOGISTICS-ONE_EN.md) |  |
| 11.17 | Yeungnam University (영남대학교; library e-book and career website) | Domestic | Unknown | Undisclosed | [INC-2026-1117-YEUNGNAM-UNIV](Korea/INC-2026-1117-YEUNGNAM-UNIV_EN.md) |  |
| 11.17 | MetaM (메타엠; customer service outsourced processor) | Domestic | Medium | Via vendor/cloud | [INC-2026-1117-METAM](Korea/INC-2026-1117-METAM_EN.md) |  |
| 11.17 | Daou Tech (다우기술; Daou Office) | Domestic | Unknown | Undisclosed | [INC-2026-1117-DAOU-OFFICE](Korea/INC-2026-1117-DAOU-OFFICE_EN.md) |  |
| 11.16 | Yebyeol Insurance (예별손해보험; LK Insurance Brokerage group insurance claim system) | Domestic | Medium | Via vendor/cloud | [INC-2026-1116-YEBYEOL-INS](Korea/INC-2026-1116-YEBYEOL-INS_EN.md) |  |
| 11.16 | Upstairs (업스테어스; used phone purchase and inventory management system) | Domestic | Unknown | Undisclosed | [INC-2026-1116-UPSTAIRS](Korea/INC-2026-1116-UPSTAIRS_EN.md) |  |
| 11.16 | University of Seoul (서울시립대학교; website) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1116-UOS-HOMEPAGE](Korea/INC-2026-1116-UOS-HOMEPAGE_EN.md) |  |
| 11.16 | Ministry of the Interior and Safety (행정안전부; government agency work email system) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1116-MOIS-WORKMAIL](Korea/INC-2026-1116-MOIS-WORKMAIL_EN.md) |  |
| 11.16 | Hansung University (한성대학교; integrated information system and webmail) | Domestic | Unknown | Undisclosed | [INC-2026-1116-HANSUNG-UNIV](Korea/INC-2026-1116-HANSUNG-UNIV_EN.md) |  |
| 11.16 | Enterin (엔터인; demo website) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1116-ENTERIN](Korea/INC-2026-1116-ENTERIN_EN.md) |  |
| 11.16 | Dong Seoul University (동서울대학교; university portal service) | Domestic | Unknown | Undisclosed | [INC-2026-1116-DONGSEOUL-UNIV](Korea/INC-2026-1116-DONGSEOUL-UNIV_EN.md) |  |
| 11.15 | Dukkubi Sesang (두꺼비세상; direct real estate trading platform Peter Pan's Good Room) | Domestic | Unknown | Undisclosed | [INC-2026-1115-PETERPAN](Korea/INC-2026-1115-PETERPAN_EN.md) |  |
| 11.15 | Modu's Jobs (모두의잡스; website) | Domestic | Unknown | Undisclosed | [INC-2026-1115-MODOOJOBS](Korea/INC-2026-1115-MODOOJOBS_EN.md) |  |
| 11.14 | 28\~30 universities (rERP) | Domestic | Medium | Direct web/API attack | [INC-2026-1114-UNIV-RERP](Korea/INC-2026-1114-UNIV-RERP_EN.md) |  |
| 11.14 | Serveone (서브원; management support system) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-1114-SERVEONE](Korea/INC-2026-1114-SERVEONE_EN.md) |  |
| 11.14 | Samsung Electronics (North American advertising vendor) | Domestic | Medium | Via vendor/cloud | [INC-2026-1114-SAMSUNG-US-ADVENDOR](Korea/INC-2026-1114-SAMSUNG-US-ADVENDOR_EN.md) |  |
| 11.14 | Korea Minting and Security Printing Corporation (한국조폐공사; mobile local gift certificate 'Chak') | Domestic | Low | Direct web/API attack | [INC-2026-1114-KOMSCO-CHAK](Korea/INC-2026-1114-KOMSCO-CHAK_EN.md) |  |
| 11.14 | Korea Invention Promotion Association (한국발명진흥회; Idearo platform) | Domestic | Low | Direct web/API attack | [INC-2026-1114-KIPA-IDEARO](Korea/INC-2026-1114-KIPA-IDEARO_EN.md) |  |
| 11.14 | Korea Federation of SMEs (중소기업중앙회; Yellow Umbrella) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1114-KBIZ-NORANUSAN](Korea/INC-2026-1114-KBIZ-NORANUSAN_EN.md) | [View](deep/INC-2026-1114-KBIZ-NORANUSAN_DEEP_EN.md) |
| 11.13 | Nexpace (넥스페이스; MapleStory Universe off-chain server) | Domestic Game | Unknown | Undisclosed | [INC-2026-1113-MAPLESTORY-UNIV](Korea/INC-2026-1113-MAPLESTORY-UNIV_EN.md) |  |
| 11.13 | Liveanywhere (리브애니웨어; month-long stay and short-term rental booking platform) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1113-LIVEANYWHERE](Korea/INC-2026-1113-LIVEANYWHERE_EN.md) |  |
| 11.13 | Kyungil University (경일대학교; faculty and staff electronic document system) | Domestic | Unknown | Undisclosed | [INC-2026-1113-KYUNGIL-UNIV](Korea/INC-2026-1113-KYUNGIL-UNIV_EN.md) |  |
| 11.13 | KB Capital (KB캐피탈; vehicle lease asset management system) | Domestic | Unknown | Undisclosed | [INC-2026-1113-KB-CAPITAL](Korea/INC-2026-1113-KB-CAPITAL_EN.md) |  |
| 11.13 | DK Techin (디케이테크인; KakaoWork) | Domestic | Unknown | Undisclosed | [INC-2026-1113-KAKAOWORK](Korea/INC-2026-1113-KAKAOWORK_EN.md) |  |
| 11.13 | Inje University (인제대학교; class operations site server) | Domestic | Unknown | Undisclosed | [INC-2026-1113-INJE-UNIV](Korea/INC-2026-1113-INJE-UNIV_EN.md) |  |
| 11.13 | Amicus Lex (아미쿠스렉스; LawForm) | Domestic | Unknown | Undisclosed | [INC-2026-1113-AMICUSLEX-LAWFORM](Korea/INC-2026-1113-AMICUSLEX-LAWFORM_EN.md) |  |
| 11.12 | NHN Dooray (NHN두레이) | Domestic | Low | Use of accounts/keys | [INC-2026-1112-NHN-DOORAY](Korea/INC-2026-1112-NHN-DOORAY_EN.md) |  |
| 11.12 | Newgem Studio (뉴젬스튜디오; TBH: Taskbar Hero) | Domestic Game | Medium | Via vendor/cloud | [INC-2026-1112-NEWGEMS-TBH](Korea/INC-2026-1112-NEWGEMS-TBH_EN.md) | [View](deep/INC-2026-1112-NEWGEMS-TBH_DEEP_EN.md) |
| 11.12 | Dong-gu, Jeonnam-Gwangju Integrated Special City (전남광주통합특별시 동구; Uri Dongne do Banjang app) | Domestic | Low | Direct web/API attack | [INC-2026-1112-DONGGU-DOBANJANG](Korea/INC-2026-1112-DONGGU-DOBANJANG_EN.md) |  |
| 11.11 | Multicampus (멀티캠퍼스; learning platform) | Domestic | Unknown | Undisclosed | [INC-2026-1111-MULTICAMPUS](Korea/INC-2026-1111-MULTICAMPUS_EN.md) |  |
| 11.10 | SOCAR (쏘카) | Domestic | Medium | Use of accounts/keys | [INC-2026-1110-SOCAR](Korea/INC-2026-1110-SOCAR_EN.md) |  |
| 11.10 | Hanil Networks (한일네트웍스; IT infrastructure subsidiary of Ubase Group) | Domestic | Unknown | Undisclosed | [INC-2026-1110-HANIL-NETWORKS](Korea/INC-2026-1110-HANIL-NETWORKS_EN.md) |  |
| 11.09 | Travolution (트래볼루션; Bank of Trip and Seoul Pass reservation management system) | Domestic | Unknown | Undisclosed | [INC-2026-1109-TRAVOLUTION](Korea/INC-2026-1109-TRAVOLUTION_EN.md) |  |
| 11.09 | SEGA and SEGA Fave (Japan) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-1109-SEGA-ARARA](global/INC-2026-1109-SEGA-ARARA_EN.md) |  |
| 11.09 | Gyeonggi Credit Guarantee Foundation (경기신용보증재단; website consultation booking system) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1109-GGSINBO](Korea/INC-2026-1109-GGSINBO_EN.md) |  |
| 11.09 | Financial Security Institute (금융보안원) | Domestic | Low | Direct web/API attack | [INC-2026-1109-FSI](Korea/INC-2026-1109-FSI_EN.md) |  |
| 11.09 | Busan University of Foreign Studies (부산외국어대학교; lifelong education center work PC) | Domestic | Unknown | Undisclosed | [INC-2026-1109-BUFS](Korea/INC-2026-1109-BUFS_EN.md) |  |
| 11.08 | SM Entertainment (SM엔터테인먼트; e-approval and other work systems, incl. affiliates) | Domestic | Unknown | Undisclosed | [INC-2026-1108-SM-ENT](Korea/INC-2026-1108-SM-ENT_EN.md) |  |
| 11.08 | Sectanine (섹타나인; payout agency service) | Domestic | Medium | Use of accounts/keys | [INC-2026-1108-SECTANINE](Korea/INC-2026-1108-SECTANINE_EN.md) |  |
| 11.07 | Signal Talk (Maru-Jan, Japan) | Overseas Game Company | Low | Direct web/API attack | [INC-2026-1107-SIGNALTALK](global/INC-2026-1107-SIGNALTALK_EN.md) |  |
| 11.07 | Mirae Asset Securities (미래에셋증권) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1107-MIRAE-SECURITIES](Korea/INC-2026-1107-MIRAE-SECURITIES_EN.md) |  |
| 11.07 | DHL Korea (outsourced headquarters employee satisfaction survey vendor) | Domestic | Medium | Via vendor/cloud | [INC-2026-1107-DHL-KOREA-EOS](Korea/INC-2026-1107-DHL-KOREA-EOS_EN.md) |  |
| 11.06 | Zoomzoomtour (줌줌투어; travel booking platform) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1106-ZOOMZOOMTOUR](Korea/INC-2026-1106-ZOOMZOOMTOUR_EN.md) |  |
| 11.06 | Double NC (더블엔씨; gifticon trading platform Nicon Naecon) | Domestic | Unknown | Undisclosed | [INC-2026-1106-NICONNICON](Korea/INC-2026-1106-NICONNICON_EN.md) |  |
| 11.06 | Hyperithm (하이퍼리즘; work servers and cloud storage) | Domestic | Unknown | Undisclosed | [INC-2026-1106-HYPERITHM](Korea/INC-2026-1106-HYPERITHM_EN.md) |  |
| 11.06 | Dukkubi Sesang (apartment living platform Apartner) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1106-APARTNER](Korea/INC-2026-1106-APARTNER_EN.md) |  |
| 11.05 | T1 | Domestic Game | High(inferred) | Via vendor/cloud | [INC-2026-1105-T1](Korea/INC-2026-1105-T1_EN.md) |  |
| 11.05 | Korea Association of Realtors (한국공인중개사협회; training institute website server) | Domestic | Unknown | Undisclosed | [INC-2026-1105-KAR-EDU](Korea/INC-2026-1105-KAR-EDU_EN.md) |  |
| 11.05 | SV Tax Firm (세무법인 에스브이; tax and bookkeeping platform Jobis) | Domestic | Unknown | Undisclosed | [INC-2026-1105-JOBIS](Korea/INC-2026-1105-JOBIS_EN.md) |  |
| 11.05 | Korea Digital Exchange (한국디지털거래소; Flybit internal groupware) | Domestic | Medium(inferred) | Via vendor/cloud (inferred) | [INC-2026-1105-FLYBIT](Korea/INC-2026-1105-FLYBIT_EN.md) |  |
| 11.03 | Goddess of Victory: NIKKE PC launcher (승리의 여신: 니케) | Domestic Game | Medium | Via vendor/cloud | [INC-2026-1103-NIKKE-LAUNCHER](Korea/INC-2026-1103-NIKKE-LAUNCHER_EN.md) | [View](deep/INC-2026-1103-NIKKE-LAUNCHER_DEEP_EN.md) |
| 11.03 | Hanyang Securities (한양증권) | Domestic | High(inferred) | Via vendor/cloud (inferred) | [INC-2026-1103-HANYANG-SECURITIES](Korea/INC-2026-1103-HANYANG-SECURITIES_EN.md) |  |
| 11.03 | Hanpass (한패스; overseas remittance and Hanpass Mobile) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1103-HANPASS](Korea/INC-2026-1103-HANPASS_EN.md) |  |
| 11.03 | Hange (Chocotto Land and others, Japan) | Overseas Game Company | Unknown | Undisclosed | [INC-2026-1103-HANGE](global/INC-2026-1103-HANGE_EN.md) |  |
| 11.02 | SEGA Fave (ALL.Net, Aime, Japan) | Overseas Game Company | Unknown | Undisclosed | [INC-2026-1102-SEGA-FAVE-ALLNET](global/INC-2026-1102-SEGA-FAVE-ALLNET_EN.md) |  |
| 11.02 | Insung Data (인성데이타; Daegu public delivery app Daeguro) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1102-DAEGURO](Korea/INC-2026-1102-DAEGURO_EN.md) |  |
| 11.01 | RSUPPORT (알서포트; RemoteCall SaaS operations site) | Domestic | Unknown | Undisclosed | [INC-2026-1101-RSUPPORT-REMOTECALL](Korea/INC-2026-1101-RSUPPORT-REMOTECALL_EN.md) |  |
| 10.30 | VT Cosmetics (브이티코스메틱; ERP system) | Domestic | Medium | Use of accounts/keys | [INC-2026-1030-VT-COSMETIC](Korea/INC-2026-1030-VT-COSMETIC_EN.md) |  |
| 10.30 | Donghaeng Media Sidae (동행미디어 시대; via processor Money Today) | Domestic | Medium | Via vendor/cloud | [INC-2026-1030-SIDAE-MONEYTODAY](Korea/INC-2026-1030-SIDAE-MONEYTODAY_EN.md) |  |
| 10.30 | Moin (모인; corporate overseas remittance Moin Biz Plus) | Domestic | Unknown | Undisclosed | [INC-2026-1030-MOIN](Korea/INC-2026-1030-MOIN_EN.md) |  |
| 10.30 | Hyundai Ezwel (현대이지웰; welfare mall member information lookup API) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1030-HYUNDAI-EZWEL](Korea/INC-2026-1030-HYUNDAI-EZWEL_EN.md) |  |
| 10.30 | Hanwha Systems (한화시스템; ICT division internal network) | Domestic | Medium(inferred) | Use of accounts/keys | [INC-2026-1030-HANWHA-SYSTEMS](Korea/INC-2026-1030-HANWHA-SYSTEMS_EN.md) |  |
| 10.30 | GS E&C (GS건설; Xi community facility reservation management system) | Domestic | Unknown | Undisclosed | [INC-2026-1030-GS-ENC-XI](Korea/INC-2026-1030-GS-ENC-XI_EN.md) |  |
| 10.29 | SK Planet (SK플래닛; Gifticon) | Domestic | Unknown | Undisclosed | [INC-2026-1029-SKPLANET-GIFTICON](Korea/INC-2026-1029-SKPLANET-GIFTICON_EN.md) |  |
| 10.29 | MyRealTrip (마이리얼트립; travel platform) | Domestic | Unknown | Undisclosed | [INC-2026-1029-MYREALTRIP](Korea/INC-2026-1029-MYREALTRIP_EN.md) |  |
| 10.29 | Jin Air (진에어) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1029-JINAIR](Korea/INC-2026-1029-JINAIR_EN.md) |  |
| 10.28 | ONDA (온다; Hotel Plus reservation management API) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1028-ONDA-HOTELPLUS](Korea/INC-2026-1028-ONDA-HOTELPLUS_EN.md) |  |
| 10.28 | Mirae Asset Global Investments (미래에셋자산운용; work web system) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1028-MIRAE-ASSET-AM](Korea/INC-2026-1028-MIRAE-ASSET-AM_EN.md) |  |
| 10.28 | Hotel Story (accommodation reservation management system) | Domestic | Medium | Use of accounts/keys | [INC-2026-1028-HOTELSTORY](Korea/INC-2026-1028-HOTELSTORY_EN.md) |  |
| 10.28 | Gowid (고위드; spend optimization GWS subscription payments) | Domestic | Medium | Use of accounts/keys | [INC-2026-1028-GOWID](Korea/INC-2026-1028-GOWID_EN.md) |  |
| 10.28 | Gmarket (G마켓) | Domestic | Low | Direct web/API attack | [INC-2026-1028-GMARKET](Korea/INC-2026-1028-GMARKET_EN.md) |  |
| 10.27 | Warhorse Studios (Czech Republic) | Overseas Game Company | Unknown | Undisclosed | [INC-2026-1027-WARHORSE](global/INC-2026-1027-WARHORSE_EN.md) |  |
| 10.27 | Spigen Korea (슈피겐코리아; overseas customer management Zendesk) | Domestic | Unknown | Via vendor/cloud (inferred) | [INC-2026-1027-SPIGEN](Korea/INC-2026-1027-SPIGEN_EN.md) |  |
| 10.27 | Bushiroad (BanG Dream! Our Notes, Japan) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-1027-BUSHIROAD](global/INC-2026-1027-BUSHIROAD_EN.md) |  |
| 10.27 | Bithumb (빗썸) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1027-BITHUMB](Korea/INC-2026-1027-BITHUMB_EN.md) |  |
| 10.26 | Mirae Asset Life Insurance (미래에셋생명) | Domestic | Unknown | Undisclosed | [INC-2026-1026-MIRAE-LIFE](Korea/INC-2026-1026-MIRAE-LIFE_EN.md) |  |
| 10.26 | Bandai Namco Group (Japan) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-1026-BANDAI-NAMCO](global/INC-2026-1026-BANDAI-NAMCO_EN.md) |  |
| 10.25 | Rims Institute (림스연구소; psychological testing website) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1025-LCSI](Korea/INC-2026-1025-LCSI_EN.md) |  |
| 10.25 | Spoon (스푼; Giftiel mobile gift certificates) | Domestic | Unknown | Undisclosed | [INC-2026-1025-GIFTYL](Korea/INC-2026-1025-GIFTYL_EN.md) |  |
| 10.24 | Ticketbay (티켓베이) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1024-TICKETBAY](Korea/INC-2026-1024-TICKETBAY_EN.md) |  |
| 10.23 | Simpol (심폴; plant specialty shopping mall) | Domestic | Unknown | Undisclosed | [INC-2026-1023-SIMPOL](Korea/INC-2026-1023-SIMPOL_EN.md) |  |
| 10.23 | Pukyong National University (국립부경대학교; tuition payment system Campus e-Moa) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-1023-PUKYONG-UNIV](Korea/INC-2026-1023-PUKYONG-UNIV_EN.md) |  |
| 10.23 | Hanjin Information Systems & Telecommunication (한진정보통신; ITSM site) | Domestic | Unknown | Undisclosed | [INC-2026-1023-HANJIN-INFO](Korea/INC-2026-1023-HANJIN-INFO_EN.md) |  |
| 10.23 | Good Smile Company (Japan) | Overseas Game Company | Medium | Direct web/API attack | [INC-2026-1023-GOOD-SMILE](global/INC-2026-1023-GOOD-SMILE_EN.md) |  |
| 10.23 | Korean Air and Asiana (대한항공·아시아나; Amadeus) | Domestic | Medium | Via vendor/cloud | [INC-2026-1023-AMADEUS-KAL-ASIANA](Korea/INC-2026-1023-AMADEUS-KAL-ASIANA_EN.md) |  |
| 10.22 | Yonsei University (연세대학교; Yonsei portal service) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1022-YONSEI-UNIV](Korea/INC-2026-1022-YONSEI-UNIV_EN.md) |  |
| 10.22 | Nol Universe (놀유니버스; employee lookup and former Interpark Tour domestic accommodation) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1022-NOL-UNIVERSE](Korea/INC-2026-1022-NOL-UNIVERSE_EN.md) |  |
| 10.22 | Meatree (미트리; online mall members and partner members) | Domestic | Unknown | Undisclosed | [INC-2026-1022-MITRI](Korea/INC-2026-1022-MITRI_EN.md) |  |
| 10.22 | Kookje University of Arts (국제예술대학교; website) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1022-KUKJE-ARTS-UNIV](Korea/INC-2026-1022-KUKJE-ARTS-UNIV_EN.md) |  |
| 10.22 | Korea Foundation (한국국제교류재단; promotional email system) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-1022-KOREA-FOUNDATION](Korea/INC-2026-1022-KOREA-FOUNDATION_EN.md) |  |
| 10.22 | Capcom (Japan) | Overseas Game Company | Unknown | Undisclosed | [INC-2026-1022-CAPCOM](global/INC-2026-1022-CAPCOM_EN.md) |  |
| 10.21 | Woongjin Compass (웅진컴퍼스; Discovery of Play) | Domestic | Unknown | Undisclosed | [INC-2026-1021-WOONGJIN-COMPASS](Korea/INC-2026-1021-WOONGJIN-COMPASS_EN.md) |  |
| 10.21 | Kobay Auction (코베이옥션; admin site) | Domestic | Unknown | Undisclosed | [INC-2026-1021-KOBAY-AUCTION](Korea/INC-2026-1021-KOBAY-AUCTION_EN.md) |  |
| 10.19 | Square Enix (Japan) | Overseas Game Company | Low | Use of accounts/keys | [INC-2026-1019-SQUARE-ENIX](global/INC-2026-1019-SQUARE-ENIX_EN.md) |  |
| 10.18 | HYBE (하이브) | Domestic | Medium(inferred) | Via vendor/cloud (inferred) | [INC-2026-1018-HYBE](Korea/INC-2026-1018-HYBE_EN.md) |  |
| 10.17 | Taekwang Network Information (태광네트웍정보; work Microsoft 365 OneDrive) | Domestic | Medium | Use of accounts/keys | [INC-2026-1017-TAEKWANG-NETINFO](Korea/INC-2026-1017-TAEKWANG-NETINFO_EN.md) |  |
| 10.17 | Daishin Securities (대신증권) | Domestic | Low | Direct web/API attack | [INC-2026-1017-DAISHIN-SECURITIES](Korea/INC-2026-1017-DAISHIN-SECURITIES_EN.md) |  |
| 10.16 | KG F&B (KG에프앤비; Hollys membership) | Domestic | Unknown | Undisclosed | [INC-2026-1016-HOLLYS](Korea/INC-2026-1016-HOLLYS_EN.md) |  |
| 10.15 | Douzone Bizon (더존비즈온) | Domestic | High | Use of accounts/keys | [INC-2026-1015-DOUZONE](Korea/INC-2026-1015-DOUZONE_EN.md) |  |
| 10.14 | Ministry of Food and Drug Safety and Korea Institute of Drug Safety & Risk Management (식품의약품안전처·한국의약품안전관리원; Drug Safety Country) | Domestic | Low | Direct web/API attack | [INC-2026-1014-MFDS-NEDRUG](Korea/INC-2026-1014-MFDS-NEDRUG_EN.md) |  |
| 10.14 | 16 financial sector companies | Domestic | Low | Direct web/API attack | [INC-2026-1014-FINANCE-16](Korea/INC-2026-1014-FINANCE-16_EN.md) | [View](deep/INC-2026-1014-FINANCE-16_DEEP_EN.md) |
| 10.12 | 38 shipping and port companies | Domestic | Medium(inferred) | Via vendor/cloud (inferred) | [INC-2026-1012-SHIPPING-38](Korea/INC-2026-1012-SHIPPING-38_EN.md) |  |
| 10.09 | Barunn Company (Barunson M Card and other mobile wedding invitations) | Domestic | Unknown | Undisclosed | [INC-2026-1009-BARUNSON-MCARD](Korea/INC-2026-1009-BARUNSON-MCARD_EN.md) |  |
| 10.08 | Creek (크릭; outsourced academic society member management, 6+ societies incl. Architectural Institute of Korea) | Domestic | Medium | Via vendor/cloud | [INC-2026-1008-CREEK-SOCIETIES](Korea/INC-2026-1008-CREEK-SOCIETIES_EN.md) |  |
| 10.07 | Metropolitan and provincial offices of education and schools (시도교육청·학교; Google Workspace for learning) | Domestic | Unknown | Use of accounts/keys | [INC-2026-1007-EDU-GOOGLE-ACCT](Korea/INC-2026-1007-EDU-GOOGLE-ACCT_EN.md) |  |
| 10.06 | Yoido Full Gospel Church (여의도순복음교회; ERP and congregant information) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-1006-YOIDO-FGC](Korea/INC-2026-1006-YOIDO-FGC_EN.md) |  |
| 10.06 | SaRang Community Church (사랑의교회; groupware and ERP) | Domestic | Medium | Use of accounts/keys | [INC-2026-1006-SARANG-CHURCH](Korea/INC-2026-1006-SARANG-CHURCH_EN.md) |  |
| 10.05 | Seoul Cyber University (서울사이버대학교; student and faculty/staff information) | Domestic | Unknown | Undisclosed | [INC-2026-1005-SEOUL-CYBER-UNIV](Korea/INC-2026-1005-SEOUL-CYBER-UNIV_EN.md) |  |
| 10.05 | Hyun Law (법무법인(유한) 현; work email) | Domestic | Unknown | Use of accounts/keys (inferred) | [INC-2026-1005-HYUN-LAW](Korea/INC-2026-1005-HYUN-LAW_EN.md) |  |
| 09.30 | Parnas Hotel & Resorts (파르나스호텔앤리조트; Parnas Rewards) | Domestic | Unknown | Undisclosed | [INC-2026-0930-PARNAS](Korea/INC-2026-0930-PARNAS_EN.md) |  |
| 09.29 | Ministry of the Interior and Safety (Government24) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0929-GOV24](Korea/INC-2026-0929-GOV24_EN.md) | [View](deep/INC-2026-0929-GOV24_DEEP_EN.md) |
| 09.29 | Dream Age (드림에이지; Arcate: Land of Exile) | Domestic Game | Unknown | Undisclosed | [INC-2026-0929-DREAMAGE-ARCHITECT](Korea/INC-2026-0929-DREAMAGE-ARCHITECT_EN.md) |  |
| 09.28 | Bank of Korea (한국은행; external online training outsourced vendor) | Domestic | Medium(inferred) | Via vendor/cloud | [INC-2026-0928-BOK-EDU-VENDOR](Korea/INC-2026-0928-BOK-EDU-VENDOR_EN.md) |  |
| 09.24 | Malgeun Soft (맑은소프트; education LMS) | Domestic | Medium | Via vendor/cloud | [INC-2026-0924-MALGNSOFT-LMS](Korea/INC-2026-0924-MALGNSOFT-LMS_EN.md) |  |
| 09.23 | Gabia (가비아) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0923-GABIA](Korea/INC-2026-0923-GABIA_EN.md) |  |
| 09.23 | Boryung Cord Blood Bank (보령제대혈은행) | Domestic | Unknown | Undisclosed | [INC-2026-0923-BORYUNG-CORDBLOOD](Korea/INC-2026-0923-BORYUNG-CORDBLOOD_EN.md) |  |
| 09.21 | Futures Schole (퓨쳐스콜레; Live Class) | Domestic | Unknown | Undisclosed | [INC-2026-0921-FUTURESCHOLE-LIVECLS](Korea/INC-2026-0921-FUTURESCHOLE-LIVECLS_EN.md) |  |
| 09.18 | Thinking Bull (생각하는황소; exam booking site) | Domestic | Unknown | Undisclosed | [INC-2026-0918-THINKING-BULL](Korea/INC-2026-0918-THINKING-BULL_EN.md) |  |
| 09.17 | eTomato (이토마토; News Tomato and Tomato TV login) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0917-ETOMATO](Korea/INC-2026-0917-ETOMATO_EN.md) |  |
| 09.16 | Korea Local Information Research & Development Institute (한국지역정보개발원; webmail) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-0916-KLID-WEBMAIL](Korea/INC-2026-0916-KLID-WEBMAIL_EN.md) |  |
| 09.16 | Kakao Games (카카오게임즈; Partners, RINK) | Domestic Game | Unknown | Direct web/API attack | [INC-2026-0916-KAKAOGAMES](Korea/INC-2026-0916-KAKAOGAMES_EN.md) |  |
| 09.16 | IoTrust (아이오트러스트; D'CENT) | Domestic | Unknown | Undisclosed | [INC-2026-0916-DCENT](Korea/INC-2026-0916-DCENT_EN.md) |  |
| 09.10 | Incheon Metropolitan City (인천광역시; goods management service vendor Company A) | Domestic | Unknown | Via vendor/cloud | [INC-2026-0910-INCHEON-CITY](Korea/INC-2026-0910-INCHEON-CITY_EN.md) |  |
| 09.10 | Apptube (앱튜브; Hitai app) | Domestic | Low | Direct web/API attack | [INC-2026-0910-HITAI](Korea/INC-2026-0910-HITAI_EN.md) |  |
| 09.09 | Toss Payments (토스페이먼츠) | Domestic | Low | Use of accounts/keys | [INC-2026-0909-TOSS-PAYMENTS](Korea/INC-2026-0909-TOSS-PAYMENTS_EN.md) |  |
| 09.09 | KOAM Payments (코엠페이먼츠; PG payment system) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-0909-KOEM-PAYMENTS](Korea/INC-2026-0909-KOEM-PAYMENTS_EN.md) |  |
| 09.09 | Gojin Motors (고진모터스; Audi official dealer internal server) | Domestic | Unknown | Undisclosed | [INC-2026-0909-GOJIN-MOTORS](Korea/INC-2026-0909-GOJIN-MOTORS_EN.md) |  |
| 09.06 | Weverse Company (위버스컴퍼니; Weverse) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0906-WEVERSE](Korea/INC-2026-0906-WEVERSE_EN.md) | [View](deep/INC-2026-0906-WEVERSE_DEEP_EN.md) |
| 09.02 | SK Innovation (SK이노베이션; internal work system) | Domestic | Unknown | Undisclosed | [INC-2026-0902-SK-INNOVATION](Korea/INC-2026-0902-SK-INNOVATION_EN.md) |  |
| 08.31 | Lotte Chemical (롯데케미칼; construction management system ECOMS) | Domestic | Unknown | Undisclosed | [INC-2026-0831-LOTTE-CHEMICAL](Korea/INC-2026-0831-LOTTE-CHEMICAL_EN.md) |  |
| 08.30 | Musinsa (무신사; 29CM) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0830-29CM](Korea/INC-2026-0830-29CM_EN.md) |  |
| 08.27 | Daehang Hospital (대항병원; website) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-0827-DAEHANG-HOSPITAL](Korea/INC-2026-0827-DAEHANG-HOSPITAL_EN.md) |  |
| 08.26 | Korea City Air Terminal (한국도심공항; official website) | Domestic | Unknown | Undisclosed | [INC-2026-0826-KCAT](Korea/INC-2026-0826-KCAT_EN.md) |  |
| 08.25 | Mecross (메크로스; integrated admin system) | Domestic | Medium | Use of accounts/keys | [INC-2026-0825-MECROSS](Korea/INC-2026-0825-MECROSS_EN.md) |  |
| 08.21 | Chungdahm JLS (정상제이엘에스; Chungdahm Language Institute member system) | Domestic | Unknown | Undisclosed | [INC-2026-0821-JUNGSANG-JLS](Korea/INC-2026-0821-JUNGSANG-JLS_EN.md) |  |
| 08.18 | Fly (플라이; delivery agency sub-processor) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-0818-PLY](Korea/INC-2026-0818-PLY_EN.md) | [View](deep/INC-2026-0818-PLY_DEEP_EN.md) |
| 08.17 | Pokémon Center UK and Germany online stores (via CEVA Logistics, UK and Germany) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-0817-POKEMON-CENTER](global/INC-2026-0817-POKEMON-CENTER_EN.md) |  |
| 08.15 | Sogang University (서강대학교; integrated login and portal SAINT) | Domestic | Low | Direct web/API attack | [INC-2026-0815-SOGANG-UNIV](Korea/INC-2026-0815-SOGANG-UNIV_EN.md) |  |
| 08.10 | Valve (Steam hardware European buyers, USA) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-0810-VALVE-STEAM](global/INC-2026-0810-VALVE-STEAM_EN.md) |  |
| 08.09 | Hanil Leisure (한일레저; Solmoro CC) | Domestic | Unknown | Undisclosed | [INC-2026-0809-SOLMORO-CC](Korea/INC-2026-0809-SOLMORO-CC_EN.md) |  |
| 08.09 | eBroadcasting (Sampro TV app) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-0809-SAMPRO-TV](Korea/INC-2026-0809-SAMPRO-TV_EN.md) |  |
| 08.05 | Kukje Pharma (국제약품; internal IT) | Domestic | Unknown | Undisclosed | [INC-2026-0805-KUKJE-PHARMA](Korea/INC-2026-0805-KUKJE-PHARMA_EN.md) |  |
| 07.30 | Cheonryong Country Club (천룡컨트리클럽; member system and website) | Domestic | Unknown | Undisclosed | [INC-2026-0730-CHEONRYONG-CC](Korea/INC-2026-0730-CHEONRYONG-CC_EN.md) |  |
| 07.28 | Takara Tomy (Duel Masters support app, Japan) | Overseas Game Company | Low(inferred) | Direct web/API attack | [INC-2026-0728-TAKARA-TOMY-DM-APP](global/INC-2026-0728-TAKARA-TOMY-DM-APP_EN.md) |  |
| 07.28 | Melloming (멜로밍) | Domestic | Medium(inferred) | Use of accounts/keys | [INC-2026-0728-MELLOMING](Korea/INC-2026-0728-MELLOMING_EN.md) |  |
| 07.27 | Wemade (위메이드; WEMIX Foundation WEMIX$) | Domestic Game | Low | Direct web/API attack | [INC-2026-0727-WEMADE-WEMIX](Korea/INC-2026-0727-WEMADE-WEMIX_EN.md) | [View](deep/INC-2026-0727-WEMADE-WEMIX_DEEP_EN.md) |
| 07.26 | Chaevi (채비; EV charging app and member system) | Domestic | Unknown | Undisclosed | [INC-2026-0726-CHAEVI](Korea/INC-2026-0726-CHAEVI_EN.md) |  |
| 07.24 | Armed Forces Medical Command (국군의무사령부; mobile medical imaging system PACS) | Domestic | Low | Direct web/API attack | [INC-2026-0724-AFMC-PACS](Korea/INC-2026-0724-AFMC-PACS_EN.md) |  |
| 07.22 | Institute of Information & Communications Technology Planning & Evaluation (정보통신기획평가원; 5 systems incl. personal information access log management system) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-0722-IITP](Korea/INC-2026-0722-IITP_EN.md) |  |
| 07.20 | Ministry of Foreign Affairs (외교부; Korea National Diplomatic Academy) | Domestic | High | Direct web/API attack | [INC-2026-0720-MOFA-KNDA](Korea/INC-2026-0720-MOFA-KNDA_EN.md) |  |
| 07.11 | Newsystock (뉴지스탁) | Domestic | Medium | Use of accounts/keys | [INC-2026-0711-NEWSYSTOCK](Korea/INC-2026-0711-NEWSYSTOCK_EN.md) |  |
| 07.10 | Cresoty (크레소티; Easy Scanner, PharmDocu) | Domestic | Unknown | Undisclosed | [INC-2026-0710-CRESOTI](Korea/INC-2026-0710-CRESOTI_EN.md) |  |
| 06.30 | Macromill Embrain (마크로밀엠브레인; Panel Power) | Domestic | Low | Use of accounts/keys | [INC-2026-0630-PANELPOWER](Korea/INC-2026-0630-PANELPOWER_EN.md) |  |
| 06.26 | Korea Food Industry Association (한국식품산업협회; training site LMS) | Domestic | Unknown | Undisclosed | [INC-2026-0626-KFIA-LMS](Korea/INC-2026-0626-KFIA-LMS_EN.md) |  |
| 06.17 | Ministry of SMEs and Startups and Korea Institute of Startup & Entrepreneurship Development (중소벤처기업부·창업진흥원; Everyone's Startup platform) | Domestic | Low | Direct web/API attack | [INC-2026-0617-MSS-MODU-STARTUP](Korea/INC-2026-0617-MSS-MODU-STARTUP_EN.md) |  |
| 06.15 | Nintendo of America (TinyPulse employee survey, USA) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-0615-NINTENDO-TINYPULSE](global/INC-2026-0615-NINTENDO-TINYPULSE_EN.md) |  |
| 06.11 | Day1 Company (데이원컴퍼니; Fastcampus) | Domestic | Medium(inferred) | Use of accounts/keys | [INC-2026-0611-DAY1-FASTCAMPUS](Korea/INC-2026-0611-DAY1-FASTCAMPUS_EN.md) |  |
| 06.05 | BGF Networks (BGF네트웍스; CU parcel delivery) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0605-CU-POST](Korea/INC-2026-0605-CU-POST_EN.md) |  |
| 06.04 | Visual Arts (Key "anemoi", Japan) | Overseas Game Company | Medium | Use of accounts/keys | [INC-2026-0604-VISUAL-ARTS](global/INC-2026-0604-VISUAL-ARTS_EN.md) |  |
| 06.04 | Well-known domestic plastic surgery clinic (name undisclosed, patient information) | Domestic | Unknown | Undisclosed | [INC-2026-0604-PLASTIC-SURGERY-0604](Korea/INC-2026-0604-PLASTIC-SURGERY-0604_EN.md) |  |
| 06.03 | TVING (티빙) | Domestic | Medium(inferred) | Use of accounts/keys | [INC-2026-0603-TVING](Korea/INC-2026-0603-TVING_EN.md) |  |
| 05.21 | Ministry of the Interior and Safety (1365 Volunteer Portal) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0521-1365-PORTAL](Korea/INC-2026-0521-1365-PORTAL_EN.md) |  |
| 05.11 | Brave Mobile (브레이브모바일; Soomgo) | Domestic | Unknown | Undisclosed | [INC-2026-0511-SOOMGO](Korea/INC-2026-0511-SOOMGO_EN.md) |  |
| 05.08 | GFN.am (GeForce NOW Armenia operator, Armenia) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-0508-GFN-AM-GEFORCE-NOW](global/INC-2026-0508-GFN-AM-GEFORCE-NOW_EN.md) |  |
| 04.18 | Lee & Lee Country Club (리앤리컨트리클럽; website) | Domestic | Unknown | Direct web/API attack (inferred) | [INC-2026-0418-LEE-N-LEE-CC](Korea/INC-2026-0418-LEE-N-LEE-CC_EN.md) |  |
| 04.17 | Ministry of Foreign Affairs (DDoS) | Domestic | Medium | Direct web/API attack | [INC-2026-0417-MOFA-DDOS](Korea/INC-2026-0417-MOFA-DDOS_EN.md) |  |
| 04.11 | Rockstar Games (USA) | Overseas Game Company | Medium | Via vendor/cloud | [INC-2026-0411-ROCKSTAR-GAMES](global/INC-2026-0411-ROCKSTAR-GAMES_EN.md) |  |
| 04.09 | SK Innovation E&S (SK이노베이션 E&S; internal server) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-0409-SK-INNOVATION-ES](Korea/INC-2026-0409-SK-INNOVATION-ES_EN.md) |  |
| 04.09 | Joycity (조이시티) | Domestic Game | Unknown | Undisclosed | [INC-2026-0409-JOYCITY](Korea/INC-2026-0409-JOYCITY_EN.md) |  |
| 04.08 | Action Power (액션파워; Daglo) | Domestic | Unknown | Undisclosed | [INC-2026-0408-DAGLO](Korea/INC-2026-0408-DAGLO_EN.md) |  |
| 03.27 | MSI Loan (엠에스아이대부; internal system) | Domestic | Unknown | Undisclosed | [INC-2026-0327-MSI-LOAN](Korea/INC-2026-0327-MSI-LOAN_EN.md) |  |
| 03.27 | Woowa Brothers (우아한형제들; Baemin) | Domestic | Medium | Via vendor/cloud | [INC-2026-0327-BAEMIN](Korea/INC-2026-0327-BAEMIN_EN.md) |  |
| 03.24 | Jinhak (진학사; Catch) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0324-CATCH](Korea/INC-2026-0324-CATCH_EN.md) |  |
| 03.22 | NR Capital Loan (앤알캐피탈대부; customer management server) | Domestic | Medium(inferred) | Use of accounts/keys (inferred) | [INC-2026-0322-NR-CAPITAL](Korea/INC-2026-0322-NR-CAPITAL_EN.md) |  |
| 03.12 | Samsung C&T (삼성물산; SSF Shop) | Domestic | Low | Use of accounts/keys | [INC-2026-0312-SSF-SHOP](Korea/INC-2026-0312-SSF-SHOP_EN.md) |  |
| 03.06 | Sunoo (선우; matchmaking service Couple.net) | Domestic | Unknown | Undisclosed | [INC-2026-0306-SUNWOO-COUPLENET](Korea/INC-2026-0306-SUNWOO-COUPLENET_EN.md) |  |
| 03.03 | Cloud Imperium Games (Star Citizen, UK) | Overseas Game Company | Unknown | Undisclosed | [INC-2026-0303-CLOUD-IMPERIUM](global/INC-2026-0303-CLOUD-IMPERIUM_EN.md) |  |
| 03.01 | Kyung Hee University (경희대학교; portal Info21) | Domestic | Low | Use of accounts/keys | [INC-2026-0301-KYUNGHEE-UNIV](Korea/INC-2026-0301-KYUNGHEE-UNIV_EN.md) |  |
| 02.04 | PS Technology (피에스테크놀러지; Pure Surface Technology, Korean subsidiary of ULVAC) | Domestic | Unknown | Undisclosed | [INC-2026-0204-PURE-SURFACE-TECH](Korea/INC-2026-0204-PURE-SURFACE-TECH_EN.md) |  |
| 01.30 | Seoul Facilities Corporation (서울시설공단; public bicycle Ttareungyi) | Domestic | Low(inferred) | Direct web/API attack | [INC-2026-0130-SEOUL-BIKE-DDAREUNGI](Korea/INC-2026-0130-SEOUL-BIKE-DDAREUNGI_EN.md) |  |
| 01.29 | Kangwon National University Hospital (강원대학교병원) | Domestic | Unknown | Undisclosed | [INC-2026-0129-KNUH-GANGWON](Korea/INC-2026-0129-KNUH-GANGWON_EN.md) |  |
| 01.27 | Chonnam National University Hospital (전남대학교병원) | Domestic | Unknown | Undisclosed | [INC-2026-0127-CNUH](Korea/INC-2026-0127-CNUH_EN.md) |  |
| 01.12 | Kyowon Group (교원그룹) | Domestic | Low(inferred) | Direct web/API attack (inferred) | [INC-2026-0112-KYOWON](Korea/INC-2026-0112-KYOWON_EN.md) | [View](deep/INC-2026-0112-KYOWON_DEEP_EN.md) |
| 01.05 | Inha University (인하대학교; academic information system and main website) | Domestic | Unknown | Undisclosed | [INC-2026-0105-INHA-UNIV](Korea/INC-2026-0105-INHA-UNIV_EN.md) |  |

## How to Add a New Incident

1. Add a row to the report's Chapter 2 table.
2. Create `Korea/INC-2026-MMDD-TARGET_KR.md` (overseas game companies: `global/`) in the same format.
3. Find attack techniques in public sources and fill the "Attack Techniques" section. If none, write undisclosed and where we looked.
4. Based on the attack techniques and failed control, write 2–3 lines of prevention checkpoints.
5. Add one line each to this list and `index.json` (newest first).

## License and Attribution

| Material | License |
|---|---|
| Records (`Korea/`, `global/`, `deep/`, `analysis/`), README, STATS, `index.json` | [CC BY 4.0](LICENSE) |
| Scripts (`scripts/`) | [MIT](scripts/LICENSE) |

Commercial use, modification and redistribution are all allowed, but **you must credit the source whenever you use this material** (the attribution condition of CC BY 4.0).

### How to Credit

Include these four items.

1. Creator: ryan1a84
2. Title and link: "2026 Security Incident Records (per incident)", https://github.com/ryan1a84/cyber-security-incidents
3. License: CC BY 4.0
4. Changes: say so if you edited or reworked the material

Example:

```
Source: ryan1a84, "2026 Security Incident Records (per incident)", https://github.com/ryan1a84/cyber-security-incidents (CC BY 4.0)
```

When quoting a single record, add its incident ID and file link.

```
Source: ryan1a84, "2026 Security Incident Records (per incident)" INC-2026-0112-KYOWON, https://github.com/ryan1a84/cyber-security-incidents/blob/main/Korea/INC-2026-0112-KYOWON_EN.md (CC BY 4.0)
```

If you processed the figures or redrew them as tables or charts, add `modified` at the end. For papers and reports, use the repository's [CITATION.cff](CITATION.cff) ("Cite this repository" on GitHub).

### Not Covered by the License

- Articles, notices and reports linked under "References" in each record belong to their copyright holders and are not covered by this license. Follow the original source's terms when you reproduce them.
- Company and organization names and trademarks belong to their owners.
- These records are compiled from public sources and their accuracy is not guaranteed (Section 5 of the license). Please check the evidence tags (`[Official]`, `[Reported]`, `[Claimed]`, `[Inferred]`) as well.
