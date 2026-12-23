한국어: [README.md](README.md)

# 2026 Overseas Security Incident Records (per incident)

These records store, one per incident, the overseas incidents used in the Chapter 5 comparison and Appendix C of the report "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)". The 23 overseas game company records are also in this folder; they are listed with domestic incidents in the [parent README](../README_EN.md) table.

- 422 overseas incidents: North America 152, Asia-Pacific/Middle East 117, Europe 97, Campaign 56
- License: CC BY 4.0. Please credit the source whenever you use it. See the [parent README](../README_EN.md#license-and-attribution).
- Record date: 2026-12-16 (by disclosure date, newest first)
- Collection scope: incidents confirmed by the company or agency, or reported by major outlets. Incidents with only attacker claims are not included. Unlike the domestic set, this is not exhaustive.
- File format and classification criteria are the same as the [parent README](../README_EN.md). Overseas records have additional fields: `region` (북미/유럽/아태·중동/캠페인: North America/Europe/Asia-Pacific/Middle East/Campaign), `country`, `ransomware`, and `chain` (one vendor's breach affecting multiple organizations).

## List

| Disclosed | Target | Region | Attack Cost | Initial Access Path | Failed Control | Record |
|---|---|---|---|---|---|---|
| 12.14 | Wizz Air (airline, Hungary) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1214-WIZZ-AIR](INC-2026-1214-WIZZ-AIR_EN.md) |
| 12.14 | Chained attacks on US state unemployment benefit and payment systems (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1214-US-STATES-UI-SYSTEMS](INC-2026-1214-US-STATES-UI-SYSTEMS_EN.md) |
| 12.12 | LOT Polish Airlines (Poland) | Europe | Medium | Use of accounts/keys | Vendor/cloud access | [INC-2026-1212-LOT-POLISH-AIRLINES](INC-2026-1212-LOT-POLISH-AIRLINES_EN.md) |
| 12.11 | US Department of State (overseas personnel payment system, USA) | North America | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1211-US-STATE-DEPT-PAYMENT](INC-2026-1211-US-STATE-DEPT-PAYMENT_EN.md) |
| 12.11 | RadNet (USA) | North America | Low(inferred) | Direct web/API attack | Patching | [INC-2026-1211-RADNET](INC-2026-1211-RADNET_EN.md) |
| 12.11 | Avant (online lending, USA) | North America | Medium | Use of accounts/keys | Vendor/cloud access | [INC-2026-1211-AVANT](INC-2026-1211-AVANT_EN.md) |
| 12.11 | Airlines via APEXX Global (Ryanair, Jet2, Virgin Atlantic) (UK and Ireland) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1211-APEXX-AIRLINES](INC-2026-1211-APEXX-AIRLINES_EN.md) |
| 12.10 | DHL Group (Germany) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions (inferred) | [INC-2026-1210-DHL](INC-2026-1210-DHL_EN.md) |
| 12.10 | Deloitte US (payroll data, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1210-DELOITTE-US-PAYROLL](INC-2026-1210-DELOITTE-US-PAYROLL_EN.md) |
| 12.10 | Changi Airport Group (Singapore) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1210-CHANGI-AIRPORT](INC-2026-1210-CHANGI-AIRPORT_EN.md) |
| 12.09 | Hargreaves Lansdown (UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1209-HARGREAVES-LANSDOWN](INC-2026-1209-HARGREAVES-LANSDOWN_EN.md) |
| 12.08 | NemesIIS (.NET/IIS remote code execution) mass exploitation (USA and multiple countries) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-1208-NEMESIIS-CVE-2026-142748](INC-2026-1208-NEMESIIS-CVE-2026-142748_EN.md) |
| 12.08 | Montbell (outdoor online store, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1208-MONTBELL](INC-2026-1208-MONTBELL_EN.md) |
| 12.08 | Australia Post (postal service, Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1208-AUSTRALIA-POST](INC-2026-1208-AUSTRALIA-POST_EN.md) |
| 12.08 | AG Insurance (Belgium) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1208-AG-INSURANCE](INC-2026-1208-AG-INSURANCE_EN.md) |
| 12.07 | Seibu HD and Seibu Prince Hotels (SEIBU PRINCE CLUB, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Authentication/authorization (inferred) | [INC-2026-1207-SEIBU-PRINCE-CLUB](INC-2026-1207-SEIBU-PRINCE-CLUB_EN.md) |
| 12.07 | Nestlé (food, Switzerland) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1207-NESTLE](INC-2026-1207-NESTLE_EN.md) |
| 12.07 | Munich Re (ERGO, MEAG) (Germany) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1207-MUNICH-RE](INC-2026-1207-MUNICH-RE_EN.md) |
| 12.07 | HashiCorp CI bot account (USA) | Campaign | Medium(inferred) | Use of accounts/keys (inferred) | Distribution integrity | [INC-2026-1207-HASHICORP-CI](INC-2026-1207-HASHICORP-CI_EN.md) |
| 12.06 | Liberty Mutual (home insurance photo submission outsourced processor, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1206-LIBERTY-MUTUAL-PHOTO-VENDOR](INC-2026-1206-LIBERTY-MUTUAL-PHOTO-VENDOR_EN.md) |
| 12.04 | Woolworths (retail, Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1204-WOOLWORTHS](INC-2026-1204-WOOLWORTHS_EN.md) |
| 12.04 | UNHCR (refugee health information system iRHIS, international organization) | Europe | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1204-UNHCR-IRHIS](INC-2026-1204-UNHCR-IRHIS_EN.md) |
| 12.04 | NRG Energy (power and energy, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1204-NRG-ENERGY](INC-2026-1204-NRG-ENERGY_EN.md) |
| 12.04 | Monash IVF (fertility treatment, Australia) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-1204-MONASH-IVF](INC-2026-1204-MONASH-IVF_EN.md) |
| 12.04 | Mixpanel (product analytics SaaS, USA) | North America | Low(inferred) | Direct web/API attack | Patching | [INC-2026-1204-MIXPANEL-MEDIA-UPLOAD](INC-2026-1204-MIXPANEL-MEDIA-UPLOAD_EN.md) |
| 12.03 | DoorDash (delivery platform, USA) | North America | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1203-DOORDASH](INC-2026-1203-DOORDASH_EN.md) |
| 12.02 | Osaic Wealth (brokerage and wealth management, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1202-OSAIC-WEALTH](INC-2026-1202-OSAIC-WEALTH_EN.md) |
| 12.02 | Fukoku Life (customer My Page, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1202-FUKOKU-LIFE](INC-2026-1202-FUKOKU-LIFE_EN.md) |
| 12.02 | Foxconn (Hon Hai Precision, Taiwan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1202-FOXCONN-WHITEARMOR](INC-2026-1202-FOXCONN-WHITEARMOR_EN.md) |
| 12.01 | Retailers via Bazaarvoice (HEMA, dm, Noel Leeming, etc.) (Netherlands, Germany, etc.) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1201-BAZAARVOICE](INC-2026-1201-BAZAARVOICE_EN.md) |
| 11.29 | JERA (power generation, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1129-JERA](INC-2026-1129-JERA_EN.md) |
| 11.27 | UK Department for Work and Pensions (DWP) (UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1127-UK-DWP](INC-2026-1127-UK-DWP_EN.md) |
| 11.27 | Octopus (transit card and payments, Hong Kong) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1127-OCTOPUS](INC-2026-1127-OCTOPUS_EN.md) |
| 11.26 | Flight Centre (travel, Australia) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access (inferred) | [INC-2026-1126-FLIGHT-CENTRE](INC-2026-1126-FLIGHT-CENTRE_EN.md) |
| 11.25 | 80+ Flemish municipalities via Inovim (Belgium) | Europe | Low | Via vendor/cloud | Vendor/cloud access | [INC-2026-1125-INOVIM-FLANDERS](INC-2026-1125-INOVIM-FLANDERS_EN.md) |
| 11.25 | 1Password (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1125-1PASSWORD](INC-2026-1125-1PASSWORD_EN.md) |
| 11.24 | Todoist (to-do management SaaS, Doist) | Campaign | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1124-TODOIST](INC-2026-1124-TODOIST_EN.md) |
| 11.24 | Radware (Cloud WAF management API, Israel) | Asia-Pacific/Middle East | Low | Direct web/API attack | Authentication/authorization | [INC-2026-1124-RADWARE-CLOUD-WAF](INC-2026-1124-RADWARE-CLOUD-WAF_EN.md) |
| 11.24 | Rackspace Spot (Kubernetes platform, USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1124-RACKSPACE-SPOT](INC-2026-1124-RACKSPACE-SPOT_EN.md) |
| 11.24 | JAXA (Earth observation data publication system, Japan) | Asia-Pacific/Middle East | Unknown | Direct web/API attack (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-1124-JAXA-EO-DATA](INC-2026-1124-JAXA-EO-DATA_EN.md) |
| 11.24 | FinCEN (US Treasury) (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1124-FINCEN](INC-2026-1124-FINCEN_EN.md) |
| 11.24 | GT13 takeover of Check Point management servers (17 countries) | Campaign | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1124-CHECKPOINT-GT13](INC-2026-1124-CHECKPOINT-GT13_EN.md) |
| 11.24 | Best Egg (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1124-BEST-EGG](INC-2026-1124-BEST-EGG_EN.md) |
| 11.23 | LaLiga (fan service platform, Spain) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1123-LALIGA-FAN-PLATFORM](INC-2026-1123-LALIGA-FAN-PLATFORM_EN.md) |
| 11.20 | Ochsner Health (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1120-OCHSNER-HEALTH](INC-2026-1120-OCHSNER-HEALTH_EN.md) |
| 11.20 | GL.iNet GoodCloud remote management (multiple countries) | Campaign | Medium | Via vendor/cloud | Vendor/cloud access (inferred) | [INC-2026-1120-GLINET-GOODCLOUD](INC-2026-1120-GLINET-GOODCLOUD_EN.md) |
| 11.20 | Cleverbridge (payment platform, Germany) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1120-CLEVERBRIDGE](INC-2026-1120-CLEVERBRIDGE_EN.md) |
| 11.20 | Bell Canada (Canada) | North America | Unknown | Undisclosed | Assets/data (inferred) | [INC-2026-1120-BELL-CANADA](INC-2026-1120-BELL-CANADA_EN.md) |
| 11.19 | Monadnock Community Hospital (USA) | North America | Unknown | Undisclosed | Availability (inferred) | [INC-2026-1119-MONADNOCK-HOSPITAL](INC-2026-1119-MONADNOCK-HOSPITAL_EN.md) |
| 11.19 | JPMorgan, Visa, Mastercard (USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1119-JPM-VISA-MASTERCARD](INC-2026-1119-JPM-VISA-MASTERCARD_EN.md) |
| 11.19 | European Commission HR system (EU (Belgium)) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1119-EC-HR](INC-2026-1119-EC-HR_EN.md) |
| 11.18 | Transport for London (TfL) (UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1118-TFL](INC-2026-1118-TFL_EN.md) |
| 11.18 | SBC Medical Group (aesthetic medicine, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Accounts/keys/sessions (inferred) | [INC-2026-1118-SBC-MEDICAL](INC-2026-1118-SBC-MEDICAL_EN.md) |
| 11.18 | Osaki Electric (smart meter manufacturer, Japan) | Asia-Pacific/Middle East | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-1118-OSAKI-ELECTRIC](INC-2026-1118-OSAKI-ELECTRIC_EN.md) |
| 11.18 | Colorado myColorado app (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1118-MYCOLORADO-APP](INC-2026-1118-MYCOLORADO-APP_EN.md) |
| 11.17 | About 40 Irish credit unions via Wellington IT (Ireland) | Europe | Low(inferred) | Direct web/API attack | Authentication/authorization (inferred) | [INC-2026-1117-WELLINGTON-IT](INC-2026-1117-WELLINGTON-IT_EN.md) |
| 11.17 | Rakuten Securities (brokerage, Japan) | Asia-Pacific/Middle East | Low | Direct web/API attack | Assets/data | [INC-2026-1117-RAKUTEN-SEC](INC-2026-1117-RAKUTEN-SEC_EN.md) |
| 11.17 | Equinor (Norway) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1117-EQUINOR](INC-2026-1117-EQUINOR_EN.md) |
| 11.17 | Access Dental Management (dental practice management, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1117-ACCESS-DENTAL](INC-2026-1117-ACCESS-DENTAL_EN.md) |
| 11.16 | RIKEN (supercomputer Fugaku operations system, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1116-RIKEN-FUGAKU](INC-2026-1116-RIKEN-FUGAKU_EN.md) |
| 11.16 | PLAID KARTE (marketing SaaS, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Authentication/authorization (inferred) | [INC-2026-1116-PLAID-KARTE](INC-2026-1116-PLAID-KARTE_EN.md) |
| 11.16 | Mitsumore (quote matching platform, Japan) | Asia-Pacific/Middle East | Low | Direct web/API attack | Authentication/authorization | [INC-2026-1116-MITSUMORE](INC-2026-1116-MITSUMORE_EN.md) |
| 11.16 | Infoblox (network security, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1116-INFOBLOX](INC-2026-1116-INFOBLOX_EN.md) |
| 11.13 | Yamada Denki (renovation management system, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1113-YAMADA-DENKI-REFORM](INC-2026-1113-YAMADA-DENKI-REFORM_EN.md) |
| 11.13 | Monex Securities (account opening system outsourced processor, Japan) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1113-MONEX-SEC-ONBOARDING](INC-2026-1113-MONEX-SEC-ONBOARDING_EN.md) |
| 11.13 | Keisei Electric Railway (Skyliner seat reservation system, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1113-KEISEI-SKYLINER](INC-2026-1113-KEISEI-SKYLINER_EN.md) |
| 11.13 | ARTEX AI intrusion campaign (multiple countries) | Campaign | Low | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1113-ARTEX-FBI](INC-2026-1113-ARTEX-FBI_EN.md) |
| 11.12 | Quantum Systems (German military drones) (Germany) | Europe | Unknown | Via vendor/cloud | Distribution integrity | [INC-2026-1112-QUANTUM-SYSTEMS](INC-2026-1112-QUANTUM-SYSTEMS_EN.md) |
| 11.12 | Premise Health (USA) | North America | Low(inferred) | Use of accounts/keys | Accounts/keys/sessions (inferred) | [INC-2026-1112-PREMISE-HEALTH](INC-2026-1112-PREMISE-HEALTH_EN.md) |
| 11.12 | N-able N-central 4EverAble2Shell (multiple countries) | Campaign | High | Direct web/API attack | Patching | [INC-2026-1112-NABLE-NCENTRAL](INC-2026-1112-NABLE-NCENTRAL_EN.md) |
| 11.12 | Expedia (USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1112-EXPEDIA](INC-2026-1112-EXPEDIA_EN.md) |
| 11.12 | BossAI AI agent attacks (11 countries incl. Taiwan, Mexico, Thailand) | Campaign | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1112-BOSSAI-CAMPAIGN](INC-2026-1112-BOSSAI-CAMPAIGN_EN.md) |
| 11.12 | Apify (web scraping platform, Czech Republic) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1112-APIFY](INC-2026-1112-APIFY_EN.md) |
| 11.11 | MSPs via ConnectWise ScreenConnect (multiple countries) | Campaign | Medium | Via vendor/cloud | Vendor/cloud access (inferred) | [INC-2026-1111-SCREENCONNECT-MSP](INC-2026-1111-SCREENCONNECT-MSP_EN.md) |
| 11.11 | Maersk (acquired company legacy systems) (Denmark) | Europe | Unknown | Undisclosed | Assets/data (inferred) | [INC-2026-1111-MAERSK](INC-2026-1111-MAERSK_EN.md) |
| 11.11 | Dentsu Digital TONARIWA (marketing platform, Japan) | Asia-Pacific/Middle East | Low | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1111-DENTSU-DIGITAL-TONARIWA](INC-2026-1111-DENTSU-DIGITAL-TONARIWA_EN.md) |
| 11.10 | Japan Chamber of Commerce and Industry (internet exam management system, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1110-JCCI-NET-EXAM](INC-2026-1110-JCCI-NET-EXAM_EN.md) |
| 11.09 | York University (Canada) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1109-YORK-UNIV](INC-2026-1109-YORK-UNIV_EN.md) |
| 11.09 | Vanderbilt University (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1109-VANDERBILT-UNIV](INC-2026-1109-VANDERBILT-UNIV_EN.md) |
| 11.09 | Sharefull (short-term work matching, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1109-SHAREFUL](INC-2026-1109-SHAREFUL_EN.md) |
| 11.09 | Abuse of trusted Qubole AWS role (multiple customers, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1109-QUBOLE-AWS-ROLE](INC-2026-1109-QUBOLE-AWS-ROLE_EN.md) |
| 11.09 | Nitori (furniture and household goods, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1109-NITORI](INC-2026-1109-NITORI_EN.md) |
| 11.09 | Frontline Education (school administration software, USA) | North America | Unknown | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1109-FRONTLINE-EDUCATION](INC-2026-1109-FRONTLINE-EDUCATION_EN.md) |
| 11.09 | Beget (hosting, Russia) | Europe | Unknown | Undisclosed | Availability (inferred) | [INC-2026-1109-BEGET-WIPER](INC-2026-1109-BEGET-WIPER_EN.md) |
| 11.06 | Amplifon Americas (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1106-AMPLIFON-AMERICAS](INC-2026-1106-AMPLIFON-AMERICAS_EN.md) |
| 11.05 | OpenSSH SSHole (multiple countries) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-1105-OPENSSH-SSHOLE](INC-2026-1105-OPENSSH-SSHOLE_EN.md) |
| 11.05 | DigiCert (USA) | North America | Low | Direct web/API attack | Assets/data | [INC-2026-1105-DIGICERT](INC-2026-1105-DIGICERT_EN.md) |
| 11.04 | RevSpring (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1104-REVSPRING](INC-2026-1104-REVSPRING_EN.md) |
| 11.04 | Crédit Mutuel Arkéa (France) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1104-CM-ARKEA](INC-2026-1104-CM-ARKEA_EN.md) |
| 11.03 | Zyxel GS1900 switch zero-day (48 countries) | Campaign | High | Direct web/API attack | Patching | [INC-2026-1103-ZYXEL-GS1900-ZERODAY](INC-2026-1103-ZYXEL-GS1900-ZERODAY_EN.md) |
| 11.03 | Opsshield cPGuard update server (multiple countries) | Campaign | Low(inferred) | Direct web/API attack | Distribution integrity | [INC-2026-1103-OPSSHIELD-CPGUARD](INC-2026-1103-OPSSHIELD-CPGUARD_EN.md) |
| 11.03 | Norad grant application portal (Norway) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1103-NORAD-GRANT-PORTAL](INC-2026-1103-NORAD-GRANT-PORTAL_EN.md) |
| 11.02 | WorkOS (USA) | North America | Low | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1102-WORKOS](INC-2026-1102-WORKOS_EN.md) |
| 11.02 | Ukrainian air raid alert app (Ukraine) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1102-UKRAINE-AIR-ALERT-APP](INC-2026-1102-UKRAINE-AIR-ALERT-APP_EN.md) |
| 11.02 | Nojima (electronics retail, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1102-NOJIMA](INC-2026-1102-NOJIMA_EN.md) |
| 11.02 | Mercado Bitcoin (virtual asset exchange, Brazil) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1102-MERCADO-BITCOIN](INC-2026-1102-MERCADO-BITCOIN_EN.md) |
| 10.30 | Ryohin Keikaku (MUJI, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Assets/data | [INC-2026-1030-RYOHIN-KEIKAKU](INC-2026-1030-RYOHIN-KEIKAKU_EN.md) |
| 10.29 | Revolve (fashion e-commerce, USA) | North America | Low(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-1029-REVOLVE](INC-2026-1029-REVOLVE_EN.md) |
| 10.29 | Polymarket (prediction market, via external script DebugBear, USA) | North America | Medium | Via vendor/cloud | Distribution integrity | [INC-2026-1029-POLYMARKET-DEBUGBEAR](INC-2026-1029-POLYMARKET-DEBUGBEAR_EN.md) |
| 10.29 | Florida Department of Education (student financial aid portal) (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1029-FLDOE-FINAID](INC-2026-1029-FLDOE-FINAID_EN.md) |
| 10.29 | Binance (virtual asset exchange, global) | Asia-Pacific/Middle East | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-1029-BINANCE](INC-2026-1029-BINANCE_EN.md) |
| 10.29 | Arara (email delivery SaaS, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-1029-ARARA](INC-2026-1029-ARARA_EN.md) |
| 10.29 | Airlines via Amadeus (Japan, Hong Kong, Singapore, Malaysia) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1029-AMADEUS-ASIA-AIRLINES](INC-2026-1029-AMADEUS-ASIA-AIRLINES_EN.md) |
| 10.27 | Sony Network Communications (So-net, plala, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1027-SONY-NETWORK-COMM](INC-2026-1027-SONY-NETWORK-COMM_EN.md) |
| 10.26 | UNM Health (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1026-UNM-HEALTH](INC-2026-1026-UNM-HEALTH_EN.md) |
| 10.23 | University of Copenhagen (Denmark) | Europe | Unknown | Undisclosed | Assets/data (inferred) | [INC-2026-1023-UCPH](INC-2026-1023-UCPH_EN.md) |
| 10.23 | ENGIE (France) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1023-ENGIE](INC-2026-1023-ENGIE_EN.md) |
| 10.22 | Railway (cloud deployment platform, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1022-RAILWAY](INC-2026-1022-RAILWAY_EN.md) |
| 10.22 | Quest Diagnostics (clinical testing, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1022-QUEST-DIAGNOSTICS](INC-2026-1022-QUEST-DIAGNOSTICS_EN.md) |
| 10.21 | SBI State Bank of India (bank, India) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1021-SBI](INC-2026-1021-SBI_EN.md) |
| 10.21 | LiteLLM supply chain PyPI/Docker (multiple countries) | Campaign | Medium | Via vendor/cloud | Distribution integrity | [INC-2026-1021-LITELLM-SUPPLY-CHAIN](INC-2026-1021-LITELLM-SUPPLY-CHAIN_EN.md) |
| 10.20 | Zeabur (developer hosting platform, Taiwan, inferred) | Asia-Pacific/Middle East | Low | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1020-ZEABUR](INC-2026-1020-ZEABUR_EN.md) |
| 10.20 | GMO Internet (Onamae.com desktop cloud, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1020-GMO-ONAMAE-DESKTOP-CLOUD](INC-2026-1020-GMO-ONAMAE-DESKTOP-CLOUD_EN.md) |
| 10.20 | Central Ohio Primary Care (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1020-COPC](INC-2026-1020-COPC_EN.md) |
| 10.19 | YumiRLink (email delivery SaaS, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-1019-YMIRLINK](INC-2026-1019-YMIRLINK_EN.md) |
| 10.19 | TeamUpdraft customer DB → WordPress site backdoors via UpdraftCentral keys (multiple countries) | Campaign | Medium | Via vendor/cloud | Accounts/keys/sessions | [INC-2026-1019-TEAMUPDRAFT-UPDRAFTCENTRAL](INC-2026-1019-TEAMUPDRAFT-UPDRAFTCENTRAL_EN.md) |
| 10.19 | Nikkei (development system, Japan) | Asia-Pacific/Middle East | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1019-NIKKEI-DEV-SYSTEM](INC-2026-1019-NIKKEI-DEV-SYSTEM_EN.md) |
| 10.19 | FirstVDS (hosting, Russia) | Europe | High(inferred) | Direct web/API attack | Assets/data (inferred) | [INC-2026-1019-FIRSTVDS](INC-2026-1019-FIRSTVDS_EN.md) |
| 10.19 | Cairn AI agent web attacks (USA, Canada, Australia, Japan) | Campaign | Low(inferred) | Direct web/API attack | Authentication/authorization (inferred) | [INC-2026-1019-CAIRN-AI-AGENT](INC-2026-1019-CAIRN-AI-AGENT_EN.md) |
| 10.17 | Plex2Shell (multiple countries) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-1017-PLEX2SHELL](INC-2026-1017-PLEX2SHELL_EN.md) |
| 10.17 | Napoleon Perdis (outsourced vendor Retail Express, Australia) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1017-NAPOLEON-PERDIS](INC-2026-1017-NAPOLEON-PERDIS_EN.md) |
| 10.17 | ConnectWise Cloud Backup → M365 tenants (multiple countries) | Campaign | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1017-CONNECTWISE-CLOUD-BACKUP](INC-2026-1017-CONNECTWISE-CLOUD-BACKUP_EN.md) |
| 10.16 | FANCL and Attenir (cosmetics online stores, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1016-FANCL-ATTENIR](INC-2026-1016-FANCL-ATTENIR_EN.md) |
| 10.16 | California Department of Education (outsourced testing organization ETS, USA) | North America | Medium | Via vendor/cloud | Accounts/keys/sessions | [INC-2026-1016-CA-DOE-ETS](INC-2026-1016-CA-DOE-ETS_EN.md) |
| 10.16 | 91APP (commerce SaaS, Taiwan) | Asia-Pacific/Middle East | Low | Direct web/API attack | Patching | [INC-2026-1016-91APP](INC-2026-1016-91APP_EN.md) |
| 10.15 | Sourcenext (software sales, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Authentication/authorization (inferred) | [INC-2026-1015-SOURCENEXT](INC-2026-1015-SOURCENEXT_EN.md) |
| 10.15 | BK Japan (Burger King Japan, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1015-BURGER-KING-JAPAN](INC-2026-1015-BURGER-KING-JAPAN_EN.md) |
| 10.15 | BeyondTrust → vCenter zero-day chain Armory Castle (multiple countries) | Campaign | High | Direct web/API attack | Patching | [INC-2026-1015-ARMORY-CASTLE-VCENTER](INC-2026-1015-ARMORY-CASTLE-VCENTER_EN.md) |
| 10.13 | Ivanti Connect Secure zero-day (multiple countries) | Campaign | High | Direct web/API attack | Patching | [INC-2026-1013-IVANTI-ICS-ZERODAY](INC-2026-1013-IVANTI-ICS-ZERODAY_EN.md) |
| 10.12 | Manipulation of refrigeration equipment at European supermarkets and blood banks (10 countries incl. France) | Campaign | Low | Direct web/API attack (inferred) | Assets/data | [INC-2026-1012-EU-FRIDGE-CONTROLLERS](INC-2026-1012-EU-FRIDGE-CONTROLLERS_EN.md) |
| 10.12 | Ahold Delhaize (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-1012-AHOLD-DELHAIZE](INC-2026-1012-AHOLD-DELHAIZE_EN.md) |
| 10.09 | Adventure (airline ticket booking Skyticket, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1009-SKYTICKET](INC-2026-1009-SKYTICKET_EN.md) |
| 10.09 | Ricardo (SMG online marketplace, Switzerland) | Europe | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-1009-RICARDO-SMG](INC-2026-1009-RICARDO-SMG_EN.md) |
| 10.09 | Via Fireworks AI (Uber, Notion, Cursor, etc.) (USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1009-FIREWORKS-AI](INC-2026-1009-FIREWORKS-AI_EN.md) |
| 10.09 | Bookoff Group Holdings (secondhand retail, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1009-BOOKOFF](INC-2026-1009-BOOKOFF_EN.md) |
| 10.08 | Swiss pension funds (Publica, etc.) via PK Softech (Switzerland) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1008-PK-SOFTECH-PUBLICA](INC-2026-1008-PK-SOFTECH-PUBLICA_EN.md) |
| 10.08 | Uzabase (NewsPicks, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1008-NEWSPICKS-USERBASE](INC-2026-1008-NEWSPICKS-USERBASE_EN.md) |
| 10.08 | Lawson (convenience stores, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1008-LAWSON](INC-2026-1008-LAWSON_EN.md) |
| 10.08 | Double Counter (Discord verification bot, France) | Europe | Low | Direct web/API attack | Assets/data | [INC-2026-1008-DOUBLE-COUNTER](INC-2026-1008-DOUBLE-COUNTER_EN.md) |
| 10.08 | Daiichikosho (outsourced processor Nippon Columbia, Japan) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1008-DAIICHI-KOSHO-NCG](INC-2026-1008-DAIICHI-KOSHO-NCG_EN.md) |
| 10.07 | IDC Frontier (cloud, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-1007-IDC-FRONTIER](INC-2026-1007-IDC-FRONTIER_EN.md) |
| 10.06 | ASOS (UK) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-1006-ASOS](INC-2026-1006-ASOS_EN.md) |
| 10.05 | Monogatari Corporation (Yakiniku King app, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1005-YAKINIKU-KING](INC-2026-1005-YAKINIKU-KING_EN.md) |
| 10.05 | University of Illinois Chicago College of Medicine (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1005-UIC-MEDICINE](INC-2026-1005-UIC-MEDICINE_EN.md) |
| 10.05 | Southern Company (power, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-1005-SOUTHERN-COMPANY](INC-2026-1005-SOUTHERN-COMPANY_EN.md) |
| 10.05 | Osaka Metropolitan University (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-1005-OSAKA-METRO-UNIV](INC-2026-1005-OSAKA-METRO-UNIV_EN.md) |
| 10.05 | Danish Central Person Register (CPR) (Denmark) | Europe | Medium(inferred) | Use of accounts/keys (inferred) | Vendor/cloud access (inferred) | [INC-2026-1005-DENMARK-CPR](INC-2026-1005-DENMARK-CPR_EN.md) |
| 10.05 | Daiwa Securities (outsourced processor Scala Communications, Japan) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-1005-DAIWA-SCALA](INC-2026-1005-DAIWA-SCALA_EN.md) |
| 10.04 | Nikkei (employee Google/MS email accounts, Japan) | Asia-Pacific/Middle East | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-1004-NIKKEI-MAIL-ACCOUNTS](INC-2026-1004-NIKKEI-MAIL-ACCOUNTS_EN.md) |
| 10.02 | Warlock ransomware exploiting SharePoint (multiple Portuguese- and Spanish-speaking countries) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-1002-WARLOCK-SHAREPOINT](INC-2026-1002-WARLOCK-SHAREPOINT_EN.md) |
| 09.25 | Times Car (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0925-TIMES-CAR](INC-2026-0925-TIMES-CAR_EN.md) |
| 09.24 | Bitget cryptocurrency exchange (Asia) | Asia-Pacific/Middle East | High | Direct web/API attack | Authentication/authorization | [INC-2026-0924-BITGET](INC-2026-0924-BITGET_EN.md) |
| 09.19 | LMU Munich student registration system (Germany) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0919-LMU-MUNICH](INC-2026-0919-LMU-MUNICH_EN.md) |
| 09.18 | WaterPlum fake job interview campaign (100+ countries) | Campaign | Medium | Use of accounts/keys (inferred) | Distribution integrity (inferred) | [INC-2026-0918-WATERPLUM-FAKE-INTERVIEW](INC-2026-0918-WATERPLUM-FAKE-INTERVIEW_EN.md) |
| 09.18 | US Defense Manpower Data Center (DMDC) (USA) | North America | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-0918-DOD-DMDC](INC-2026-0918-DOD-DMDC_EN.md) |
| 09.17 | BigCommerce stores (via Ribon app, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0917-BIGCOMMERCE-RIBON](INC-2026-0917-BIGCOMMERCE-RIBON_EN.md) |
| 09.16 | Gyazo (Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-0916-GYAZO](INC-2026-0916-GYAZO_EN.md) |
| 09.15 | VMware vCenter Syslog RCE exploited by ransomware (47 countries) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-0915-VCENTER-SYSLOG-RANSOMWARE](INC-2026-0915-VCENTER-SYSLOG-RANSOMWARE_EN.md) |
| 09.15 | CenterPoint Energy (USA) | North America | Low(inferred) | Direct web/API attack (inferred) | Authentication/authorization (inferred) | [INC-2026-0915-CENTERPOINT](INC-2026-0915-CENTERPOINT_EN.md) |
| 09.12 | Revolut (UK) | Europe | Medium(inferred) | Use of accounts/keys (inferred) | Authentication/authorization (inferred) | [INC-2026-0912-REVOLUT](INC-2026-0912-REVOLUT_EN.md) |
| 09.11 | Digital Agency Government Solution Service (GSS) (Japan) | Asia-Pacific/Middle East | Low | Direct web/API attack | Patching | [INC-2026-0911-JP-DIGITAL-AGENCY](INC-2026-0911-JP-DIGITAL-AGENCY_EN.md) |
| 09.09 | Trezor and others via Brevo (email delivery SaaS) (France) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0909-BREVO-TREZOR](INC-2026-0909-BREVO-TREZOR_EN.md) |
| 09.08 | Veradigm (via vendor, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0908-VERADIGM](INC-2026-0908-VERADIGM_EN.md) |
| 09.08 | Greenberg Traurig law firm (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0908-GREENBERG-TRAURIG](INC-2026-0908-GREENBERG-TRAURIG_EN.md) |
| 09.08 | Florida Department of Highway Safety and Motor Vehicles DAVID (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0908-FLHSMV-DAVID](INC-2026-0908-FLHSMV-DAVID_EN.md) |
| 09.07 | Springfield Public Schools (Massachusetts, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0907-SPRINGFIELD-SCHOOLS](INC-2026-0907-SPRINGFIELD-SCHOOLS_EN.md) |
| 09.07 | Everett City Hall (Massachusetts, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0907-EVERETT-CITY](INC-2026-0907-EVERETT-CITY_EN.md) |
| 09.05 | Mathspace (Australia) | Asia-Pacific/Middle East | High(inferred) | Direct web/API attack | Authentication/authorization (inferred) | [INC-2026-0905-MATHSPACE](INC-2026-0905-MATHSPACE_EN.md) |
| 09.05 | JetBrains Cadence (Czech Republic) | Europe | Low | Direct web/API attack | Patching | [INC-2026-0905-JETBRAINS-CADENCE](INC-2026-0905-JETBRAINS-CADENCE_EN.md) |
| 09.03 | Quinn Emanuel law firm (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0903-QUINN-EMANUEL](INC-2026-0903-QUINN-EMANUEL_EN.md) |
| 09.01 | Novocure (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0901-NOVOCURE](INC-2026-0901-NOVOCURE_EN.md) |
| 09.01 | IDScan.net (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0901-IDSCAN](INC-2026-0901-IDSCAN_EN.md) |
| 08.28 | McKesson (pharmaceutical distribution and healthcare IT, USA) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0828-MCKESSON](INC-2026-0828-MCKESSON_EN.md) |
| 08.27 | Manchester Airports Group MAG (Manchester, Stansted, East Midlands, UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0827-MAG-AIRPORTS](INC-2026-0827-MAG-AIRPORTS_EN.md) |
| 08.27 | US Bureau of Alcohol, Tobacco, Firearms and Explosives ATF (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0827-ATF](INC-2026-0827-ATF_EN.md) |
| 08.26 | Boston Scientific (medical devices, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0826-BOSTON-SCIENTIFIC](INC-2026-0826-BOSTON-SCIENTIFIC_EN.md) |
| 08.25 | Los Angeles County Museum of Art LACMA (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0825-LACMA](INC-2026-0825-LACMA_EN.md) |
| 08.24 | Nutex Health (hospital operator, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0824-NUTEX-HEALTH](INC-2026-0824-NUTEX-HEALTH_EN.md) |
| 08.21 | Zimbra mail server SNMP vulnerability CVE-2026-73570 mass exploitation (multiple countries) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-0821-ZIMBRA-SNMP](INC-2026-0821-ZIMBRA-SNMP_EN.md) |
| 08.21 | Toronto Hospital for Sick Children SickKids (Canada) | North America | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-0821-SICKKIDS](INC-2026-0821-SICKKIDS_EN.md) |
| 08.21 | Apollo Global Management (private equity, USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0821-APOLLO](INC-2026-0821-APOLLO_EN.md) |
| 08.20 | Alation (data catalog and AI data SaaS, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0820-ALATION](INC-2026-0820-ALATION_EN.md) |
| 08.17 | University of Texas at San Antonio UTSA (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0817-UTSA](INC-2026-0817-UTSA_EN.md) |
| 08.17 | Sakura Internet (cloud and hosting, Japan) | Asia-Pacific/Middle East | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0817-SAKURA-INTERNET](INC-2026-0817-SAKURA-INTERNET_EN.md) |
| 08.16 | SafePal (virtual asset hardware wallet, country unknown) | Campaign | Low(inferred) | Direct web/API attack | Authentication/authorization (inferred) | [INC-2026-0816-SAFEPAL](INC-2026-0816-SAFEPAL_EN.md) |
| 08.16 | Bits of Gold (virtual asset brokerage, Israel) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0816-BITS-OF-GOLD](INC-2026-0816-BITS-OF-GOLD_EN.md) |
| 08.16 | Upper Austria Chamber of Labour AK OÖ (Austria) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0816-AK-OOE](INC-2026-0816-AK-OOE_EN.md) |
| 08.14 | Heights Finance (consumer lending, USA) | North America | Medium(inferred) | Via vendor/cloud | Vendor/cloud access (inferred) | [INC-2026-0814-HEIGHTS-FINANCE](INC-2026-0814-HEIGHTS-FINANCE_EN.md) |
| 08.14 | French Ministry of Economy and Finance Directorate General of Public Finances DGFiP (France) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0814-FRANCE-DGFIP](INC-2026-0814-FRANCE-DGFIP_EN.md) |
| 08.13 | Trezor (hardware wallet, via logistics firm ShipMonk, Czech Republic) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0813-TREZOR-SHIPMONK](INC-2026-0813-TREZOR-SHIPMONK_EN.md) |
| 08.13 | Latvian Road Traffic Safety Directorate CSDD (Latvia) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0813-LATVIA-CSDD](INC-2026-0813-LATVIA-CSDD_EN.md) |
| 08.12 | Taiwanese government agencies (attacks using AI agents, Taiwan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0812-TAIWAN-GOV-AI](INC-2026-0812-TAIWAN-GOV-AI_EN.md) |
| 08.12 | 'City-Forum' Salesforce/ServiceNow guest portal data theft campaign (multiple countries) | Campaign | Low | Direct web/API attack | Authentication/authorization | [INC-2026-0812-CITY-FORUM](INC-2026-0812-CITY-FORUM_EN.md) |
| 08.11 | Wesco (industrial distribution, USA) | North America | Medium(inferred) | Via vendor/cloud (inferred) | Vendor/cloud access (inferred) | [INC-2026-0811-WESCO](INC-2026-0811-WESCO_EN.md) |
| 08.10 | REXT (retailer operating WonderGOO, Shinseido, JEANS MATE, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0810-REXT](INC-2026-0810-REXT_EN.md) |
| 08.10 | MyDr (electronic medical records platform, Poland) | Europe | Low(inferred) | Direct web/API attack (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0810-MYDR](INC-2026-0810-MYDR_EN.md) |
| 08.08 | Distribution of backdoored installers via TrueConf server vulnerability exploitation (Head Mare, Russia) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-0808-TRUECONF-HEADMARE](INC-2026-0808-TRUECONF-HEADMARE_EN.md) |
| 08.08 | Small Polish combined heat and power plant (OT attack via private APN, Poland) | Europe | Low | Direct web/API attack (inferred) | Authentication/authorization (inferred) | [INC-2026-0808-POLAND-CHP-APN](INC-2026-0808-POLAND-CHP-APN_EN.md) |
| 08.07 | Levi Strauss & Co. (apparel, USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0807-LEVI-STRAUSS](INC-2026-0807-LEVI-STRAUSS_EN.md) |
| 08.07 | Fidelity Services Group (private security company, South Africa) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0807-FIDELITY-SERVICES](INC-2026-0807-FIDELITY-SERVICES_EN.md) |
| 08.06 | Swiss Federal Office of Information Technology, Systems and Telecommunication BIT (SharePoint server, Switzerland) | Europe | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-0806-SWISS-BIT-SHAREPOINT](INC-2026-0806-SWISS-BIT-SHAREPOINT_EN.md) |
| 08.06 | UNC6671 help desk voice phishing campaign (Wall Street hedge funds incl. Point72, USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0806-HEDGEFUND-VISHING](INC-2026-0806-HEDGEFUND-VISHING_EN.md) |
| 08.06 | Framework (laptop maker, via Metabase, USA) | North America | High | Via vendor/cloud | Vendor/cloud access | [INC-2026-0806-FRAMEWORK-METABASE](INC-2026-0806-FRAMEWORK-METABASE_EN.md) |
| 08.06 | CEC (IT services and data centers, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0806-CEC-DATACENTER](INC-2026-0806-CEC-DATACENTER_EN.md) |
| 08.05 | North Carolina Ports Authority (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0805-NC-PORTS](INC-2026-0805-NC-PORTS_EN.md) |
| 08.05 | European retailers via CEVA Logistics (bol, De Bijenkorf, Valve, etc., Netherlands, etc.) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0805-CEVA-LOGISTICS](INC-2026-0805-CEVA-LOGISTICS_EN.md) |
| 08.04 | Georgia water utilities Columbus Water Works and Clayton County Water Authority (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0804-GA-WATER-UTILITIES](INC-2026-0804-GA-WATER-UTILITIES_EN.md) |
| 08.04 | UK charities via Beacon CRM (UK) | Europe | Low(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0804-BEACON-CRM](INC-2026-0804-BEACON-CRM_EN.md) |
| 08.03 | Police legal database PNLD (UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0803-UK-PNLD](INC-2026-0803-UK-PNLD_EN.md) |
| 08.02 | Hungarian State Treasury Magyar Államkincstár (agriculture and rural development paying agency, Hungary) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0802-HU-STATE-TREASURY](INC-2026-0802-HU-STATE-TREASURY_EN.md) |
| 08.01 | E-Store (Eストアー; shopping mall builder SaaS Shopserve, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0801-ESTORE-SHOPSERVE](INC-2026-0801-ESTORE-SHOPSERVE_EN.md) |
| 07.30 | Court Services Victoria (Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0730-COURT-SERVICES-VICTORIA](INC-2026-0730-COURT-SERVICES-VICTORIA_EN.md) |
| 07.29 | UK Department for Education (DfE, UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0729-UK-DFE](INC-2026-0729-UK-DFE_EN.md) |
| 07.29 | Romanian National Administration of Penitentiaries (ANP, Romania) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0729-ROMANIA-PRISONS-ANP](INC-2026-0729-ROMANIA-PRISONS-ANP_EN.md) |
| 07.29 | Analog Devices (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0729-ANALOG-DEVICES](INC-2026-0729-ANALOG-DEVICES_EN.md) |
| 07.28 | Romanian National Agency for Cadastre and Land Registration (ANCPI, Romania) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0728-ROMANIA-ANCPI](INC-2026-0728-ROMANIA-ANCPI_EN.md) |
| 07.27 | 30+ Minnesota water utilities (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0727-MINNESOTA-WATER-OT](INC-2026-0727-MINNESOTA-WATER-OT_EN.md) |
| 07.27 | Bank of Baroda (India) | Asia-Pacific/Middle East | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0727-BANK-OF-BARODA](INC-2026-0727-BANK-OF-BARODA_EN.md) |
| 07.27 | AnMed (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0727-ANMED](INC-2026-0727-ANMED_EN.md) |
| 07.24 | Thialf ice stadium (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0724-THIALF](INC-2026-0724-THIALF_EN.md) |
| 07.24 | OnTrac (OnTrac/LaserShip, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0724-ONTRAC](INC-2026-0724-ONTRAC_EN.md) |
| 07.23 | Unlimited Technology Systems (UTS, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0723-UNLIMITED-TECHNOLOGY-SYSTEMS](INC-2026-0723-UNLIMITED-TECHNOLOGY-SYSTEMS_EN.md) |
| 07.23 | Downies Collectables (Downies, Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0723-DOWNIES-COLLECTABLES](INC-2026-0723-DOWNIES-COLLECTABLES_EN.md) |
| 07.22 | Upbound Group (Upbound/Acima, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0722-UPBOUND-ACIMA](INC-2026-0722-UPBOUND-ACIMA_EN.md) |
| 07.22 | University City (Missouri, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0722-UNIVERSITY-CITY-MO](INC-2026-0722-UNIVERSITY-CITY-MO_EN.md) |
| 07.22 | Origin Energy (Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0722-ORIGIN-ENERGY](INC-2026-0722-ORIGIN-ENERGY_EN.md) |
| 07.22 | Companies using PTC Windchill/FlexPLM (Cl0p inferred, multiple countries) | Campaign | Low(inferred) | Direct web/API attack | Patching | [INC-2026-0722-CLOP-PTC-WINDCHILL](INC-2026-0722-CLOP-PTC-WINDCHILL_EN.md) |
| 07.22 | Chick-fil-A (USA) | North America | Low | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0722-CHICK-FIL-A](INC-2026-0722-CHICK-FIL-A_EN.md) |
| 07.22 | Brinks Home (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0722-BRINKS-HOME](INC-2026-0722-BRINKS-HOME_EN.md) |
| 07.21 | Stadler Rail (Switzerland) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0721-STADLER-RAIL](INC-2026-0721-STADLER-RAIL_EN.md) |
| 07.20 | Craneware (UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0720-CRANEWARE](INC-2026-0720-CRANEWARE_EN.md) |
| 07.17 | EY (Ernst & Young, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0717-EY](INC-2026-0717-EY_EN.md) |
| 07.17 | Abbott (USA) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0717-ABBOTT](INC-2026-0717-ABBOTT_EN.md) |
| 07.16 | Partnered Health (Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0716-PARTNERED-HEALTH](INC-2026-0716-PARTNERED-HEALTH_EN.md) |
| 07.16 | Hugging Face (USA) | North America | High | Direct web/API attack | Accounts/keys/sessions | [INC-2026-0716-HUGGING-FACE](INC-2026-0716-HUGGING-FACE_EN.md) |
| 07.16 | fairlife (Coca-Cola subsidiary, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0716-FAIRLIFE](INC-2026-0716-FAIRLIFE_EN.md) |
| 07.15 | Loyalist College (Canada) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0715-LOYALIST-COLLEGE](INC-2026-0715-LOYALIST-COLLEGE_EN.md) |
| 07.15 | Greene County (Georgia, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0715-GREENE-COUNTY-GA](INC-2026-0715-GREENE-COUNTY-GA_EN.md) |
| 07.15 | AsyncAPI npm packages (open source, multiple countries) | Campaign | Low | Direct web/API attack | Distribution integrity | [INC-2026-0715-ASYNCAPI-NPM](INC-2026-0715-ASYNCAPI-NPM_EN.md) |
| 07.14 | Lifeline Australia (Lifeline, Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0714-LIFELINE-AUSTRALIA](INC-2026-0714-LIFELINE-AUSTRALIA_EN.md) |
| 07.13 | Nihon Kotsu (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0713-NIHON-KOTSU](INC-2026-0713-NIHON-KOTSU_EN.md) |
| 07.13 | Nichirei Logistics Group (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0713-NICHIREI](INC-2026-0713-NICHIREI_EN.md) |
| 07.13 | Lidl (Germany) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0713-LIDL](INC-2026-0713-LIDL_EN.md) |
| 07.11 | Jscrambler npm package (package published by a security vendor, multiple countries) | Campaign | Medium | Use of accounts/keys | Distribution integrity | [INC-2026-0711-JSCRAMBLER-NPM](INC-2026-0711-JSCRAMBLER-NPM_EN.md) |
| 07.10 | Royal Foods (Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0710-ROYAL-FOODS](INC-2026-0710-ROYAL-FOODS_EN.md) |
| 07.09 | Network Japan (株式会社ネットワークジャパン, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0709-NETWORK-JAPAN](INC-2026-0709-NETWORK-JAPAN_EN.md) |
| 07.08 | AssuranceAmerica (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0708-ASSURANCEAMERICA](INC-2026-0708-ASSURANCEAMERICA_EN.md) |
| 07.08 | Accenture (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0708-ACCENTURE](INC-2026-0708-ACCENTURE_EN.md) |
| 07.07 | Wasabi (株式会社ワサビ, Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack (inferred) | Assets/data (inferred) | [INC-2026-0707-WASABI-DEV-ENV](INC-2026-0707-WASABI-DEV-ENV_EN.md) |
| 07.03 | Singapore Land Authority (SLA, Singapore) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Assets/data | [INC-2026-0703-SINGAPORE-LAND-AUTHORITY](INC-2026-0703-SINGAPORE-LAND-AUTHORITY_EN.md) |
| 07.02 | Meitetsu Kyosho (名鉄協商, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0702-MEITETSU-KYOSHO](INC-2026-0702-MEITETSU-KYOSHO_EN.md) |
| 07.01 | MCBS (medical billing outsourced processor, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0701-MCBS](INC-2026-0701-MCBS_EN.md) |
| 07.01 | US Department of Homeland Security information sharing network (DHS HSIN, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0701-DHS-HSIN](INC-2026-0701-DHS-HSIN_EN.md) |
| 06.30 | Nissan North America (PeopleSoft payroll system, USA) | North America | High | Direct web/API attack | Patching | [INC-2026-0630-NISSAN-NA-PEOPLESOFT](INC-2026-0630-NISSAN-NA-PEOPLESOFT_EN.md) |
| 06.30 | Musashino University (school corporation server, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0630-MUSASHINO-UNIV](INC-2026-0630-MUSASHINO-UNIV_EN.md) |
| 06.26 | Trenitalia (Italy) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0626-TRENITALIA](INC-2026-0626-TRENITALIA_EN.md) |
| 06.24 | Nidec Chaun-Choung Technology (Nidec Taiwan subsidiary, Taiwan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0624-NIDEC-CHAUN-CHOUNG](INC-2026-0624-NIDEC-CHAUN-CHOUNG_EN.md) |
| 06.23 | Tata Electronics (India) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0623-TATA-ELECTRONICS](INC-2026-0623-TATA-ELECTRONICS_EN.md) |
| 06.23 | KDDI mail system for ISP operators (@nifty, BIGLOBE, J:COM, etc., Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-0623-KDDI-ISP-MAIL](INC-2026-0623-KDDI-ISP-MAIL_EN.md) |
| 06.23 | Bajaj Auto (India) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0623-BAJAJ-AUTO](INC-2026-0623-BAJAJ-AUTO_EN.md) |
| 06.22 | London Hydro (Canada) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0622-LONDON-HYDRO](INC-2026-0622-LONDON-HYDRO_EN.md) |
| 06.19 | Belgian State Security Service VSSE (Belgium) | Europe | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-0619-BELGIUM-VSSE](INC-2026-0619-BELGIUM-VSSE_EN.md) |
| 06.18 | Texas Parks and Wildlife Department TPWD (USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0618-TEXAS-TPWD](INC-2026-0618-TEXAS-TPWD_EN.md) |
| 06.18 | ShapedPlugin WordPress Pro plugin update tampering (multiple countries) | Campaign | Medium | Via vendor/cloud | Distribution integrity | [INC-2026-0618-SHAPEDPLUGIN-WP](INC-2026-0618-SHAPEDPLUGIN-WP_EN.md) |
| 06.18 | Eastman Kodak (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0618-EASTMAN-KODAK](INC-2026-0618-EASTMAN-KODAK_EN.md) |
| 06.17 | New South Wales Rural Fire Service NSW RFS (Australia) | Asia-Pacific/Middle East | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0617-NSW-RFS](INC-2026-0617-NSW-RFS_EN.md) |
| 06.17 | Salesforce data theft via Klue (LastPass, BeyondTrust, etc., Canada and USA) | Campaign | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0617-KLUE-SALESFORCE](INC-2026-0617-KLUE-SALESFORCE_EN.md) |
| 06.16 | 15 malicious AI plugins on JetBrains Marketplace (multiple countries) | Campaign | Medium | Via vendor/cloud | Distribution integrity | [INC-2026-0616-JETBRAINS-MARKETPLACE-AI-PLUGINS](INC-2026-0616-JETBRAINS-MARKETPLACE-AI-PLUGINS_EN.md) |
| 06.15 | China-linked UNC6508 compromise of REDCap research servers (USA and Canada) | North America | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-0615-UNC6508-REDCAP](INC-2026-0615-UNC6508-REDCAP_EN.md) |
| 06.15 | iRhythm Technologies (USA) | North America | Medium(inferred) | Via vendor/cloud (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0615-IRHYTHM](INC-2026-0615-IRHYTHM_EN.md) |
| 06.14 | 4 Iranian banks (Melli, Tejarat, Saderat, Export Development Bank, Iran) | Asia-Pacific/Middle East | Unknown | Undisclosed | Availability (inferred) | [INC-2026-0614-IRAN-BANKS](INC-2026-0614-IRAN-BANKS_EN.md) |
| 06.13 | FortiBleed FortiGate account theft (194 countries) | Campaign | Low | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0613-FORTIBLEED](INC-2026-0613-FORTIBLEED_EN.md) |
| 06.11 | Novo Nordisk (Denmark) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0611-NOVO-NORDISK](INC-2026-0611-NOVO-NORDISK_EN.md) |
| 06.10 | University of Nottingham (UK) | Europe | High(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-0610-UNIV-NOTTINGHAM](INC-2026-0610-UNIV-NOTTINGHAM_EN.md) |
| 06.10 | Oracle PeopleSoft zero-day (CVE-2026-35273) mass exploitation (USA, etc.) | Campaign | High | Direct web/API attack | Patching | [INC-2026-0610-ORACLE-PEOPLESOFT](INC-2026-0610-ORACLE-PEOPLESOFT_EN.md) |
| 06.10 | Mackay Sugar (Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0610-MACKAY-SUGAR](INC-2026-0610-MACKAY-SUGAR_EN.md) |
| 06.10 | Kyushu University (lab terminal, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0610-KYUSHU-UNIV](INC-2026-0610-KYUSHU-UNIV_EN.md) |
| 06.09 | ServiceNow customer instances (unauthenticated API, USA) | North America | Low | Direct web/API attack | Authentication/authorization | [INC-2026-0609-SERVICENOW-API](INC-2026-0609-SERVICENOW-API_EN.md) |
| 06.08 | SoFi Hong Kong securities subsidiary (Hong Kong) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0608-SOFI-HONG-KONG](INC-2026-0608-SOFI-HONG-KONG_EN.md) |
| 06.08 | Government messenger Tchap (France) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0608-FRANCE-TCHAP](INC-2026-0608-FRANCE-TCHAP_EN.md) |
| 06.05 | 73 Microsoft GitHub repositories (Miasma worm, USA) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0605-MICROSOFT-GITHUB-MIASMA](INC-2026-0605-MICROSOFT-GITHUB-MIASMA_EN.md) |
| 06.05 | DentaQuest (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0605-DENTAQUEST](INC-2026-0605-DENTAQUEST_EN.md) |
| 06.04 | University of Oxford (career platform CareerConnect, UK) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0604-OXFORD-CAREERCONNECT](INC-2026-0604-OXFORD-CAREERCONNECT_EN.md) |
| 06.04 | IronWorm npm supply chain attack (36 packages, multiple countries) | Campaign | Medium | Use of accounts/keys | Distribution integrity | [INC-2026-0604-IRONWORM-NPM](INC-2026-0604-IRONWORM-NPM_EN.md) |
| 06.02 | Atlas Menu (GTA V/CS2 cheat selling service, country unknown) | Campaign | Unknown | Undisclosed | Undisclosed | [INC-2026-0602-ATLAS-MENU-CHEAT](INC-2026-0602-ATLAS-MENU-CHEAT_EN.md) |
| 06.01 | Red Hat npm packages (@redhat-cloud-services, Miasma worm, USA) | North America | Medium | Use of accounts/keys | Distribution integrity | [INC-2026-0601-REDHAT-NPM-MIASMA](INC-2026-0601-REDHAT-NPM-MIASMA_EN.md) |
| 06.01 | Iran-linked 'Ababil of Minab' destructive attacks (USA, Israel, Türkiye) | Campaign | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0601-ABABIL-MINAB-WIPER](INC-2026-0601-ABABIL-MINAB-WIPER_EN.md) |
| 05.31 | UN World Food Programme WFP Gaza self-registration app (Palestine) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0531-WFP-GAZA](INC-2026-0531-WFP-GAZA_EN.md) |
| 05.28 | Paytel (correctional facility calling service, USA) | North America | Low | Direct web/API attack | Assets/data | [INC-2026-0528-PAY-TEL](INC-2026-0528-PAY-TEL_EN.md) |
| 05.26 | UK Visa Portal (UK visa application agent site, UK) | Europe | Low | Direct web/API attack | Assets/data | [INC-2026-0526-UK-VISA-PORTAL](INC-2026-0526-UK-VISA-PORTAL_EN.md) |
| 05.26 | Charter Communications (Spectrum, USA) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0526-CHARTER](INC-2026-0526-CHARTER_EN.md) |
| 05.22 | Lithuanian State Enterprise Centre of Registers (Lithuania) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0522-LITHUANIA-REGISTERS](INC-2026-0522-LITHUANIA-REGISTERS_EN.md) |
| 05.21 | Cardinal Services (HR and payroll provider, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0521-CARDINAL-SERVICES](INC-2026-0521-CARDINAL-SERVICES_EN.md) |
| 05.20 | Sefas (bank document software company, Frost Bank customer information, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0520-SEFAS-FROST-BANK](INC-2026-0520-SEFAS-FROST-BANK_EN.md) |
| 05.18 | NYC Health + Hospitals (New York City public hospitals, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0518-NYC-HEALTH-HOSPITALS](INC-2026-0518-NYC-HEALTH-HOSPITALS_EN.md) |
| 05.15 | THORChain (decentralized cross-chain trading protocol, Switzerland) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0515-THORCHAIN](INC-2026-0515-THORCHAIN_EN.md) |
| 05.15 | Recrea (hotel check-in system tabiq, Japan) | Asia-Pacific/Middle East | Low | Direct web/API attack | Assets/data | [INC-2026-0515-REQREA-TABIQ](INC-2026-0515-REQREA-TABIQ_EN.md) |
| 05.14 | Cisco Catalyst SD-WAN vulnerability mass exploitation (multiple countries) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-0514-CISCO-SDWAN](INC-2026-0514-CISCO-SDWAN_EN.md) |
| 05.12 | Škoda German importer online shop (Germany) | Europe | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-0512-SKODA-DE-SHOP](INC-2026-0512-SKODA-DE-SHOP_EN.md) |
| 05.12 | Foxconn North American plant (Taiwan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0512-FOXCONN-NA](INC-2026-0512-FOXCONN-NA_EN.md) |
| 05.12 | American Lending Center (small business lender, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0512-AMERICAN-LENDING-CENTER](INC-2026-0512-AMERICAN-LENDING-CENTER_EN.md) |
| 05.11 | West Pharmaceutical Services (pharmaceutical packaging, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0511-WEST-PHARMA](INC-2026-0511-WEST-PHARMA_EN.md) |
| 05.11 | TanStack and Nx Console chained supply chain attacks (TeamPCP, multiple countries) | Campaign | Medium | Via vendor/cloud | Distribution integrity | [INC-2026-0511-TANSTACK-SUPPLY-CHAIN](INC-2026-0511-TANSTACK-SUPPLY-CHAIN_EN.md) |
| 05.05 | DAEMON Tools installer tampering (AVB Disc Soft, multiple countries) | Campaign | Unknown | Via vendor/cloud | Distribution integrity | [INC-2026-0505-DAEMON-TOOLS](INC-2026-0505-DAEMON-TOOLS_EN.md) |
| 05.04 | Braintrust (AI evaluation platform, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0504-BRAINTRUST](INC-2026-0504-BRAINTRUST_EN.md) |
| 05.03 | Sistemi Informativi (IBM Italy subsidiary, Italy) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0503-IBM-SISTEMI-INFORMATIVI](INC-2026-0503-IBM-SISTEMI-INFORMATIVI_EN.md) |
| 05.01 | Trellix (security vendor, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0501-TRELLIX](INC-2026-0501-TRELLIX_EN.md) |
| 05.01 | Mediaworks (Hungarian pro-government media company, Hungary) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0501-MEDIAWORKS](INC-2026-0501-MEDIAWORKS_EN.md) |
| 05.01 | Instructure (Canvas LMS, USA) | North America | Low(inferred) | Direct web/API attack | Authentication/authorization | [INC-2026-0501-INSTRUCTURE-CANVAS](INC-2026-0501-INSTRUCTURE-CANVAS_EN.md) |
| 04.30 | Denso (group companies in Italy and Morocco, Japan) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0430-DENSO](INC-2026-0430-DENSO_EN.md) |
| 04.28 | Checkmarx KICS second tampering and Bitwarden CLI npm (Israel) | Campaign | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0428-CHECKMARX](INC-2026-0428-CHECKMARX_EN.md) |
| 04.24 | ADT (USA) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0424-ADT](INC-2026-0424-ADT_EN.md) |
| 04.23 | Sri Lanka Ministry of Finance (Sri Lanka) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0423-SRI-LANKA-MOF](INC-2026-0423-SRI-LANKA-MOF_EN.md) |
| 04.22 | Rituals (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0422-RITUALS](INC-2026-0422-RITUALS_EN.md) |
| 04.21 | Canada Life (insurance, Canada) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0421-CANADA-LIFE](INC-2026-0421-CANADA-LIFE_EN.md) |
| 04.21 | Adaptavist Group (Atlassian partner, UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0421-ADAPTAVIST](INC-2026-0421-ADAPTAVIST_EN.md) |
| 04.20 | France Titres (ANTS, France) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0420-FRANCE-TITRES](INC-2026-0420-FRANCE-TITRES_EN.md) |
| 04.19 | Vercel (USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0419-VERCEL](INC-2026-0419-VERCEL_EN.md) |
| 04.17 | Pricon Microelectronics (Yamaichi Electronics subsidiary, Philippines) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0417-PRICON](INC-2026-0417-PRICON_EN.md) |
| 04.16 | Shun Hing Group (Panasonic distributor, Hong Kong) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0416-SHUN-HING](INC-2026-0416-SHUN-HING_EN.md) |
| 04.15 | Autovista Group (automotive data, UK) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0415-AUTOVISTA](INC-2026-0415-AUTOVISTA_EN.md) |
| 04.14 | McGraw-Hill (USA) | North America | Low | Direct web/API attack | Authentication/authorization | [INC-2026-0414-MCGRAW-HILL](INC-2026-0414-MCGRAW-HILL_EN.md) |
| 04.13 | Basic-Fit (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0413-BASIC-FIT](INC-2026-0413-BASIC-FIT_EN.md) |
| 04.12 | Booking.com (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0412-BOOKING-COM](INC-2026-0412-BOOKING-COM_EN.md) |
| 04.10 | Winona County (Minnesota, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0410-WINONA-COUNTY](INC-2026-0410-WINONA-COUNTY_EN.md) |
| 04.08 | Los Angeles City Attorney's Office (LAPD documents, USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0408-LA-CITY-ATTORNEY](INC-2026-0408-LA-CITY-ATTORNEY_EN.md) |
| 04.08 | ChipSoft (healthcare software vendor, Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0408-CHIPSOFT](INC-2026-0408-CHIPSOFT_EN.md) |
| 04.08 | Bitcoin Depot (USA) | North America | Unknown | Undisclosed | Accounts/keys/sessions (inferred) | [INC-2026-0408-BITCOIN-DEPOT](INC-2026-0408-BITCOIN-DEPOT_EN.md) |
| 04.07 | Customers integrated with Anodot (multiple countries) | Campaign | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0407-ANODOT-SAAS](INC-2026-0407-ANODOT-SAAS_EN.md) |
| 04.06 | Signature Healthcare (Brockton Hospital, USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0406-SIGNATURE-HEALTHCARE](INC-2026-0406-SIGNATURE-HEALTHCARE_EN.md) |
| 04.06 | Jones Day (law firm, USA) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0406-JONES-DAY](INC-2026-0406-JONES-DAY_EN.md) |
| 04.03 | YCC Information Systems (municipal outsourced processor, Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0403-YCC-INFO-SYSTEM](INC-2026-0403-YCC-INFO-SYSTEM_EN.md) |
| 04.02 | Duales (remittance app Duc, Canada) | North America | Low | Direct web/API attack | Assets/data | [INC-2026-0402-DUC-APP](INC-2026-0402-DUC-APP_EN.md) |
| 04.01 | St. Joseph County (Indiana, USA) | North America | Medium(inferred) | Via vendor/cloud (inferred) | Vendor/cloud access (inferred) | [INC-2026-0401-ST-JOSEPH-COUNTY](INC-2026-0401-ST-JOSEPH-COUNTY_EN.md) |
| 03.31 | Mercor (AI recruiting and data labeling, USA) | North America | Medium | Via vendor/cloud | Distribution integrity | [INC-2026-0331-MERCOR](INC-2026-0331-MERCOR_EN.md) |
| 03.30 | CareCloud (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0330-CARECLOUD](INC-2026-0330-CARECLOUD_EN.md) |
| 03.27 | European Commission Europa hosting (EU/Belgium) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0327-EUROPEAN-COMMISSION](INC-2026-0327-EUROPEAN-COMMISSION_EN.md) |
| 03.26 | AFC Ajax (Netherlands) | Europe | Low(inferred) | Direct web/API attack | Accounts/keys/sessions (inferred) | [INC-2026-0326-AJAX](INC-2026-0326-AJAX_EN.md) |
| 03.25 | Port Authority of Vigo (Spain) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0325-PORT-OF-VIGO](INC-2026-0325-PORT-OF-VIGO_EN.md) |
| 03.25 | Dutch Police (Netherlands) | Europe | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0325-NL-POLITIE](INC-2026-0325-NL-POLITIE_EN.md) |
| 03.24 | LiteLLM PyPI package tampering (TeamPCP, multiple countries) | Campaign | Medium(inferred) | Use of accounts/keys (inferred) | Distribution integrity | [INC-2026-0324-LITELLM-PYPI](INC-2026-0324-LITELLM-PYPI_EN.md) |
| 03.24 | Infinite Campus (student information SaaS, USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0324-INFINITE-CAMPUS](INC-2026-0324-INFINITE-CAMPUS_EN.md) |
| 03.24 | French Ministry of Education COMPAS (France) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0324-FR-EDUCATION-COMPAS](INC-2026-0324-FR-EDUCATION-COMPAS_EN.md) |
| 03.23 | Dutch Ministry of Finance (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0323-NL-MINFIN](INC-2026-0323-NL-MINFIN_EN.md) |
| 03.23 | MLIT Child-rearing Eco Home Support Program secretariat server (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0323-MLIT-KOSODATE-ECOHOME](INC-2026-0323-MLIT-KOSODATE-ECOHOME_EN.md) |
| 03.23 | Crunchyroll (USA) | North America | Medium(inferred) | Via vendor/cloud (inferred) | Vendor/cloud access (inferred) | [INC-2026-0323-CRUNCHYROLL](INC-2026-0323-CRUNCHYROLL_EN.md) |
| 03.22 | Resolv Labs (USR stablecoin, global) | Campaign | Medium(inferred) | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0322-RESOLV-USR](INC-2026-0322-RESOLV-USR_EN.md) |
| 03.19 | TeamPCP Trivy/GitHub Actions supply chain attack (multiple countries) | Campaign | Medium | Use of accounts/keys | Distribution integrity | [INC-2026-0319-TEAMPCP-TRIVY](INC-2026-0319-TEAMPCP-TRIVY_EN.md) |
| 03.19 | Navia Benefit Solutions (USA) | North America | Low | Direct web/API attack | Authentication/authorization | [INC-2026-0319-NAVIA](INC-2026-0319-NAVIA_EN.md) |
| 03.19 | Mazda (Japan) | Asia-Pacific/Middle East | Low(inferred) | Direct web/API attack | Patching (inferred) | [INC-2026-0319-MAZDA](INC-2026-0319-MAZDA_EN.md) |
| 03.19 | Hotel Nikko Princess Kyoto (Expedia admin account, Japan) | Asia-Pacific/Middle East | Medium(inferred) | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0319-HOTEL-NIKKO-KYOTO-EXPEDIA](INC-2026-0319-HOTEL-NIKKO-KYOTO-EXPEDIA_EN.md) |
| 03.18 | DarkSword iOS exploit chain (Saudi Arabia, Türkiye, Malaysia, Ukraine) | Campaign | High | Direct web/API attack | Patching | [INC-2026-0318-DARKSWORD-IOS](INC-2026-0318-DARKSWORD-IOS_EN.md) |
| 03.18 | Interlock ransomware exploiting Cisco Secure FMC zero-day CVE-2026-20131 (multiple countries) | Campaign | High | Direct web/API attack | Patching | [INC-2026-0318-CISCO-FMC-INTERLOCK](INC-2026-0318-CISCO-FMC-INTERLOCK_EN.md) |
| 03.18 | Aura (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0318-AURA](INC-2026-0318-AURA_EN.md) |
| 03.17 | Medica Publishing (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0317-MEDICA](INC-2026-0317-MEDICA_EN.md) |
| 03.16 | UK Companies House (UK) | Europe | Low | Direct web/API attack | Authentication/authorization | [INC-2026-0316-COMPANIES-HOUSE](INC-2026-0316-COMPANIES-HOUSE_EN.md) |
| 03.13 | Intuitive Surgical (da Vinci surgical robot, USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0313-INTUITIVE](INC-2026-0313-INTUITIVE_EN.md) |
| 03.12 | Viking Line (passenger shipping company, Finland) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0312-VIKING-LINE](INC-2026-0312-VIKING-LINE_EN.md) |
| 03.12 | Telus Digital (Canada) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0312-TELUS-DIGITAL](INC-2026-0312-TELUS-DIGITAL_EN.md) |
| 03.12 | Loblaw (Canada's largest food and pharmacy retailer, Canada) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0312-LOBLAW](INC-2026-0312-LOBLAW_EN.md) |
| 03.11 | Stryker (USA) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0311-STRYKER](INC-2026-0311-STRYKER_EN.md) |
| 03.10 | Nippon Swagelok FST (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0310-SWAGELOK-JAPAN](INC-2026-0310-SWAGELOK-JAPAN_EN.md) |
| 03.10 | Starbucks employee portal Partner Central (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0310-STARBUCKS](INC-2026-0310-STARBUCKS_EN.md) |
| 03.10 | KDDI Web Communications CPI (business rental servers, Japan) | Asia-Pacific/Middle East | Low | Direct web/API attack | Availability | [INC-2026-0310-KDDI-WEB-CPI-DDOS](INC-2026-0310-KDDI-WEB-CPI-DDOS_EN.md) |
| 03.09 | Signal/WhatsApp account takeover phishing campaign (multiple countries) | Campaign | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0309-SIGNAL-ACCOUNT-PHISHING](INC-2026-0309-SIGNAL-ACCOUNT-PHISHING_EN.md) |
| 03.09 | Ericsson US entity (USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0309-ERICSSON-US](INC-2026-0309-ERICSSON-US_EN.md) |
| 03.06 | Murata Manufacturing (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0306-MURATA](INC-2026-0306-MURATA_EN.md) |
| 03.05 | Wikimedia Foundation Meta-Wiki (USA) | North America | Low(inferred) | Use of accounts/keys (inferred) | Distribution integrity (inferred) | [INC-2026-0305-WIKIMEDIA-META](INC-2026-0305-WIKIMEDIA-META_EN.md) |
| 03.04 | HungerRush (restaurant ordering and POS platform, USA) | North America | Medium | Via vendor/cloud | Accounts/keys/sessions | [INC-2026-0304-HUNGERRUSH](INC-2026-0304-HUNGERRUSH_EN.md) |
| 03.03 | LexisNexis Legal & Professional (USA) | North America | Low(inferred) | Direct web/API attack (inferred) | Patching (inferred) | [INC-2026-0303-LEXISNEXIS](INC-2026-0303-LEXISNEXIS_EN.md) |
| 03.03 | AkzoNobel US site (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0303-AKZONOBEL](INC-2026-0303-AKZONOBEL_EN.md) |
| 02.27 | ManoMano (France) | Europe | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0227-MANOMANO](INC-2026-0227-MANOMANO_EN.md) |
| 02.24 | Wynn Resorts (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0224-WYNN-RESORTS](INC-2026-0224-WYNN-RESORTS_EN.md) |
| 02.24 | UFP Technologies (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0224-UFP-TECHNOLOGIES](INC-2026-0224-UFP-TECHNOLOGIES_EN.md) |
| 02.24 | Olympique de Marseille (France) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0224-OLYMPIQUE-MARSEILLE](INC-2026-0224-OLYMPIQUE-MARSEILLE_EN.md) |
| 02.24 | CarGurus (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0224-CARGURUS](INC-2026-0224-CARGURUS_EN.md) |
| 02.20 | AI-assisted mass intrusion into 600+ FortiGate devices (55 countries) | Campaign | Low | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0220-FORTIGATE-AI](INC-2026-0220-FORTIGATE-AI_EN.md) |
| 02.19 | University of Mississippi Medical Center UMMC (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0219-UMMC](INC-2026-0219-UMMC_EN.md) |
| 02.19 | Advantest (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0219-ADVANTEST](INC-2026-0219-ADVANTEST_EN.md) |
| 02.18 | French Directorate General of Public Finances FICOBA (France) | Europe | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0218-FICOBA](INC-2026-0218-FICOBA_EN.md) |
| 02.17 | Washington Hotel (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0217-WASHINGTON-HOTEL](INC-2026-0217-WASHINGTON-HOTEL_EN.md) |
| 02.17 | UNC6201 exploitation of Dell RecoverPoint for VMs zero-day (multiple countries) | Campaign | High | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0217-DELL-RECOVERPOINT](INC-2026-0217-DELL-RECOVERPOINT_EN.md) |
| 02.13 | Nippon Medical School Musashi Kosugi Hospital (Japan) | Asia-Pacific/Middle East | Medium(inferred) | Via vendor/cloud | Vendor/cloud access | [INC-2026-0213-NMS-MUSASHIKOSUGI](INC-2026-0213-NMS-MUSASHIKOSUGI_EN.md) |
| 02.13 | Figure Technology Solutions (USA) | North America | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0213-FIGURE](INC-2026-0213-FIGURE_EN.md) |
| 02.13 | DavaIndia Pharmacy (India) | Asia-Pacific/Middle East | Low | Direct web/API attack | Authentication/authorization | [INC-2026-0213-DAVAINDIA](INC-2026-0213-DAVAINDIA_EN.md) |
| 02.12 | Odido (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0212-ODIDO](INC-2026-0212-ODIDO_EN.md) |
| 02.12 | BeyondTrust remote support RCE mass exploitation CVE-2026-1731 (multiple countries) | Campaign | Low | Direct web/API attack | Patching | [INC-2026-0212-BEYONDTRUST](INC-2026-0212-BEYONDTRUST_EN.md) |
| 02.11 | Phishing via hijacked Outlook add-in AgreeTo (multiple countries) | Campaign | Low | Via vendor/cloud | Distribution integrity | [INC-2026-0211-AGREETO-OUTLOOK-ADDIN](INC-2026-0211-AGREETO-OUTLOOK-ADDIN_EN.md) |
| 02.09 | SmarterTools (USA) | North America | Low | Direct web/API attack | Patching | [INC-2026-0209-SMARTERTOOLS](INC-2026-0209-SMARTERTOOLS_EN.md) |
| 02.09 | Four Singapore telcos Singtel, StarHub, M1, SIMBA (Singapore) | Asia-Pacific/Middle East | High | Direct web/API attack | Patching | [INC-2026-0209-SG-TELCOS-UNC3886](INC-2026-0209-SG-TELCOS-UNC3886_EN.md) |
| 02.06 | GEX (ジェックス) (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0206-GEX](INC-2026-0206-GEX_EN.md) |
| 02.06 | Flickr (USA) | North America | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0206-FLICKR](INC-2026-0206-FLICKR_EN.md) |
| 02.06 | Ivanti EPMM compromise at European government agencies (Netherlands, EU, Finland) | Europe | High | Direct web/API attack | Patching | [INC-2026-0206-EU-GOV-IVANTI-EPMM](INC-2026-0206-EU-GOV-IVANTI-EPMM_EN.md) |
| 02.06 | BridgePay Network Solutions (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0206-BRIDGEPAY](INC-2026-0206-BRIDGEPAY_EN.md) |
| 02.05 | Substack (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0205-SUBSTACK](INC-2026-0205-SUBSTACK_EN.md) |
| 02.04 | Conpet (Romania) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0204-CONPET](INC-2026-0204-CONPET_EN.md) |
| 02.03 | Sapienza University of Rome (Italy) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0203-SAPIENZA](INC-2026-0203-SAPIENZA_EN.md) |
| 01.29 | Ivanti EPMM zero-day CVE-2026-1281/1340 (multiple countries) | Campaign | High | Direct web/API attack | Patching | [INC-2026-0129-IVANTI-EPMM](INC-2026-0129-IVANTI-EPMM_EN.md) |
| 01.26 | Asmarq D style web (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0126-ASMARK-DSTYLE](INC-2026-0126-ASMARK-DSTYLE_EN.md) |
| 01.24 | Polish renewable energy plants and combined heat and power plants (Poland) | Europe | Low(inferred) | Direct web/API attack | Patching | [INC-2026-0124-POLAND-ENERGY](INC-2026-0124-POLAND-ENERGY_EN.md) |
| 01.22 | Voice-phishing-linked SSO phishing kit campaign (multiple countries) | Campaign | Medium | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0122-VISHING-SSO-KIT](INC-2026-0122-VISHING-SSO-KIT_EN.md) |
| 01.21 | Cisco Unified CM zero-day CVE-2026-20045 (multiple countries) | Campaign | High | Direct web/API attack | Patching | [INC-2026-0121-CISCO-UCM](INC-2026-0121-CISCO-UCM_EN.md) |
| 01.20 | UStrive (USA) | North America | Low | Direct web/API attack | Authentication/authorization | [INC-2026-0120-USTRIVE](INC-2026-0120-USTRIVE_EN.md) |
| 01.16 | Minnesota Department of Human Services MnCHOICES (USA) | North America | Low | Use of accounts/keys | Authentication/authorization | [INC-2026-0116-MINNESOTA-DHS](INC-2026-0116-MINNESOTA-DHS_EN.md) |
| 01.15 | Grubhub (USA) | North America | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0115-GRUBHUB](INC-2026-0115-GRUBHUB_EN.md) |
| 01.14 | Victoria Department of Education (Australia) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0114-VIC-EDUCATION](INC-2026-0114-VIC-EDUCATION_EN.md) |
| 01.14 | Bluspark Global (USA) | North America | Low | Direct web/API attack | Authentication/authorization | [INC-2026-0114-BLUSPARK](INC-2026-0114-BLUSPARK_EN.md) |
| 01.13 | AZ Monica hospital (Belgium) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0113-AZ-MONICA](INC-2026-0113-AZ-MONICA_EN.md) |
| 01.12 | Target (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0112-TARGET](INC-2026-0112-TARGET_EN.md) |
| 01.12 | Endesa and Energía XXI (Spain) | Europe | Medium(inferred) | Use of accounts/keys (inferred) | Accounts/keys/sessions (inferred) | [INC-2026-0112-ENDESA](INC-2026-0112-ENDESA_EN.md) |
| 01.12 | Betterment (USA) | North America | Medium | Via vendor/cloud | Accounts/keys/sessions | [INC-2026-0112-BETTERMENT](INC-2026-0112-BETTERMENT_EN.md) |
| 01.10 | Eurail B.V. (Netherlands) | Europe | Unknown | Undisclosed | Undisclosed | [INC-2026-0110-EURAIL](INC-2026-0110-EURAIL_EN.md) |
| 01.08 | Okinawa Prefectural College of Nursing (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0108-OKINAWA-NURSING](INC-2026-0108-OKINAWA-NURSING_EN.md) |
| 01.08 | K.UNO (ケイ・ウノ) (Japan) | Asia-Pacific/Middle East | Unknown | Direct web/API attack (inferred) | Undisclosed | [INC-2026-0108-KEI-UNO](INC-2026-0108-KEI-UNO_EN.md) |
| 01.07 | Tokyo Metropolitan University (Japan) | Asia-Pacific/Middle East | Medium(inferred) | Use of accounts/keys | Accounts/keys/sessions | [INC-2026-0107-TOKYO-METRO-UNIV](INC-2026-0107-TOKYO-METRO-UNIV_EN.md) |
| 01.07 | Kowa Emori (興和江守) (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0107-KOWA-EMORI](INC-2026-0107-KOWA-EMORI_EN.md) |
| 01.06 | Mizuho Leasing (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0106-MIZUHO-LEASING](INC-2026-0106-MIZUHO-LEASING_EN.md) |
| 01.06 | Canvas (カンバス) (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0106-CANVASS](INC-2026-0106-CANVASS_EN.md) |
| 01.05 | Ledger and others via Global-e (Israel) | Asia-Pacific/Middle East | Medium | Via vendor/cloud | Vendor/cloud access | [INC-2026-0105-GLOBAL-E-LEDGER](INC-2026-0105-GLOBAL-E-LEDGER_EN.md) |
| 01.05 | CAC Academic Support Navi (Japan) | Asia-Pacific/Middle East | Unknown | Undisclosed | Undisclosed | [INC-2026-0105-CAC-ACADEMIC-SUPPORT-NAVI](INC-2026-0105-CAC-ACADEMIC-SUPPORT-NAVI_EN.md) |
| 01.02 | Monroe University (USA) | North America | Unknown | Undisclosed | Undisclosed | [INC-2026-0102-MONROE-UNIV](INC-2026-0102-MONROE-UNIV_EN.md) |
| 01.02 | Illinois Department of Human Services IDHS (USA) | North America | Low | Direct web/API attack | Assets/data | [INC-2026-0102-ILLINOIS-DHS](INC-2026-0102-ILLINOIS-DHS_EN.md) |
