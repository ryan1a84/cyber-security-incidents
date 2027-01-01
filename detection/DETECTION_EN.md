한국어: [DETECTION.md](DETECTION.md)

# Detection Points by Intrusion Path

> Record date 2026-12-30. 24 items, 97 conditions, linked to real incidents in this repository.

- `[Source]` A detection method given by an authority, product vendor or security firm, with a link to the source.
- `[Suggested]` A condition this repository suggests from the causes in the records (44 of 97). **These have not been tested in a real environment.** The numbers are starting values, so replace them with your own baseline.
- ATT&CK numbers are this repository's mapping.
- Example incidents are listed newest first by disclosure date.

## Where to start

| Situation | Check first |
|---|---|
| Web or app that serves member data | W1, W2, A1 |
| Windows IIS servers exposed to the internet | W5, W4 |
| VPN, firewall or virtualization appliances | W7, A6 |
| Outside vendors do remote maintenance | C1, C5 |
| Online payment pages | C3 |
| In-house development and CI | C4, A3 |
| Game services | G1, G2, A1 |
| Responding to an incident with no known path yet | P1, P2, P3 |

## Direct web/API attack

### W1. Sequential or bulk lookup of other people's data (IDOR, excessive responses)

- **Logs:** API gateway and web access logs. Login ID, requested object ID and response size must be logged together.
- [Suggested] One session or token reads 50 or more different member or order numbers in 10 minutes
- [Suggested] Requested object ID differs from the login ID, yet the response is 200
- [Source] Watching only the error rate misses successful reads. Include the volume of normal (200) responses in alerts ([OGP, Parking.sg incident write-up (2026.12.15)](https://opengovsg.substack.com/p/parkingsg-security-incident-how-did))
- **Reducing false positives:** Put support and settlement batch accounts on an allowlist
- **ATT&CK:** T1190
- **Examples:** 2026.12.28 [Glowdayz (글로우데이즈) (Glowpick profile API, separate case)](../Korea/2026/INC-2026-1228-GLOWPICK-API_EN.md), 2026.12.14 [Parking.sg (government parking app back office, Singapore)](../global/2026/INC-2026-1214-PARKING-SG_EN.md), 2026.11.26 [Sh Suhyup Bank (Sh수협은행; website personal information lookup service)](../Korea/2026/INC-2026-1126-SUHYUP-BANK_EN.md), 2026.11.26 [GoGoVan Korea (고고밴코리아; corporate logistics platform GoGoX)](../Korea/2026/INC-2026-1126-GOGOX_EN.md), 2026.10.14 [16 financial sector companies](../Korea/2026/INC-2026-1014-FINANCE-16_EN.md)

### W2. APIs and test pages open without authentication

- **Logs:** API gateway and WAF logs. Record whether an auth token was present as a field.
- [Suggested] An API that returns personal data answers 200 to a request without an auth token
- [Suggested] test, dev, swagger or actuator paths answer 200 on a production domain
- [Suggested] An old API version with no calls for months is called again
- **Reducing false positives:** Exclude health checks and public APIs by path
- **ATT&CK:** T1190
- **Examples:** 2026.11.27 [NHN Waplat (NHN와플랫)](../Korea/2026/INC-2026-1127-NHN-WAPLAT_EN.md), 2026.11.27 [Goodoc (굿닥)](../Korea/2026/INC-2026-1127-GOODOC_EN.md), 2026.10.14 [Ministry of Food and Drug Safety and Korea Institute of Drug Safety & Risk Management (식품의약품안전처·한국의약품안전관리원; Drug Safety Country)](../Korea/2026/INC-2026-1014-MFDS-NEDRUG_EN.md), 2026.10.14 [16 financial sector companies](../Korea/2026/INC-2026-1014-FINANCE-16_EN.md), 2026.09.10 [Apptube (앱튜브; Hitai app)](../Korea/2026/INC-2026-0910-HITAI_EN.md)

### W3. Database reads through SQL injection or search features

- **Logs:** WAF, web error logs, database audit logs
- [Suggested] UNION, SLEEP or information\_schema in search and list parameters (including double encoding)
- [Suggested] The web service database account queries information\_schema or reads 10 times more rows than usual
- [Suggested] A burst of requests to one URL that differ only in parameters, together with database error responses
- **Reducing false positives:** Run statistics and admin searches under a separate database account
- **ATT&CK:** T1190
- **Examples:** 2026.12.26 [MatrixCloud (매트릭스클라우드) (contact center solution; clients incl. Dongwon F&B)](../Korea/2026/INC-2026-1226-MATRIXCLOUD_EN.md), 2026.12.22 [NineView (나인뷰) (stock education platform Najuda / Najuda School)](../Korea/2026/INC-2026-1222-NINEVIEW-NAJUDA_EN.md), 2026.12.21 [KT Cloud (KT클라우드) (groupware BizOffice)](../Korea/2026/INC-2026-1221-KTCLOUD-BIZOFFICE_EN.md), 2026.12.09 [SOOP (SOOP Store / 숲토어)](../Korea/2026/INC-2026-1209-SOOP_EN.md), 2026.12.07 [Korea Science Academy of KAIST (한국과학영재학교; academic system and campus messenger)](../Korea/2026/INC-2026-1207-KSA-ACADEMIC_EN.md)

### W4. Web shell execution after file upload

- **Logs:** Web server process creation (Sysmon 1, 4688, auditd), file creation (Sysmon 11), web access logs
- [Source] cmd.exe, whoami.exe or hostname.exe directly under w3wp.exe ([Huntress, NemesIIS analysis (updated 2026.12.15)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [Source] A .jsp on a path with no normal use returns several MB to a POST ([PTC, Windchill advisory (updated 2026.8.26)](https://www.ptc.com/en/about/trust-center/advisory-center/active-advisories/windchill-flexplm-rce-vulnerability))
- [Suggested] A php-fpm, java or tomcat process runs sh, bash or cmd
- [Suggested] Requests for script extensions (.jsp, .aspx, .php) in upload folders answer 200
- **Reducing false positives:** Exclude files created by deployment tools by time and account
- **ATT&CK:** T1190, T1505.003
- **Examples:** 2026.12.28 [KERIS (한국교육학술정보원) (RISS academic research service)](../Korea/2026/INC-2026-1228-KERIS-RISS_EN.md), 2026.12.09 [Far East University (극동대학교; student competency development system)](../Korea/2026/INC-2026-1209-KDU-UNIV_EN.md), 2026.11.25 [Korea Productivity Center (한국생산성본부; Edutech Center online training site)](../Korea/2026/INC-2026-1125-KPC-EDUTECH_EN.md), 2026.10.22 [Kookje University of Arts (국제예술대학교; website)](../Korea/2026/INC-2026-1022-KUKJE-ARTS-UNIV_EN.md), 2026.10.06 [Yoido Full Gospel Church (여의도순복음교회; ERP and congregant information)](../Korea/2026/INC-2026-1006-YOIDO-FGC_EN.md)

### W5. NemesIIS on IIS and ASP.NET (CVE-2026-142748)

- **Logs:** IIS logs, HTTP.sys error logs, Sysmon 1, 11 and 23, Security 4663
- [Source] w3wp.exe runs vbc.exe twice in a row, and cmd.exe output is saved to Windows\TEMP\o\_\*.txt ([Huntress, NemesIIS analysis (updated 2026.12.15)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [Source] WinSxS aspnet\_webadmin paths in IIS logs, with requests within one second that differ only in folder name (404 then 200) ([Huntress, NemesIIS analysis (updated 2026.12.15)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [Source] findstr under w3wp.exe searches for machineKey or validationKey ([Huntress, NemesIIS analysis (updated 2026.12.15)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [Source] X-NemesIIS response header. Also check requests rejected by HTTP.sys ([Infrawatch, NemesIIS and ARTEX (2026.12.11)](https://infrawatch.com/blog/artex-us-government-servers-nemesiis))
- [Source] The loader lives only in memory, so restart every application pool after patching ([SOCRadar, NemesIIS campaign (2026.12.12)](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/))
- **Reducing false positives:** Compilation (vbc.exe) alone can be a normal deployment. Look for file reads within about 10 seconds of it
- **ATT&CK:** T1190
- **Examples:** 2026.12.16 [US Department of Justice (emergency communications system, USA)](../global/2026/INC-2026-1216-US-DOJ-EMERGENCY-COMMS_EN.md), 2026.12.15 [Rapides Parish Sheriff's Office (Louisiana, USA)](../global/2026/INC-2026-1215-RAPIDES-PARISH-SHERIFF_EN.md), 2026.12.14 [City of Omaha and Douglas County (Nebraska, USA)](../global/2026/INC-2026-1214-OMAHA-DOUGLAS-COUNTY_EN.md), 2026.12.14 [San Diego Superior Court (California, USA)](../global/2026/INC-2026-1214-SAN-DIEGO-SUPERIOR-COURT_EN.md), 2026.12.08 [NemesIIS (.NET/IIS remote code execution) mass exploitation (USA and multiple countries)](../global/2026/INC-2026-1208-NEMESIIS-CVE-2026-142748_EN.md)

### W6. Vulnerabilities in business servers exposed to the internet

- **Logs:** Access and application logs of each product
- [Source] PeopleSoft: POST /PSEMHUB/hub and /PSIGW/HttpListeningConnector from external IPs. Outbound TCP 445 from the server ([Google GTIG, PeopleSoft (2026.6.11)](https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-targets-education-sector-oracle-exploit))
- [Source] Windchill: POST to /Windchill/login/\*.jsp, X-windchill-req header ([PTC, Windchill advisory (updated 2026.8.26)](https://www.ptc.com/en/about/trust-center/advisory-center/active-advisories/windchill-flexplm-rce-vulnerability))
- [Source] SharePoint: abnormal requests to /\_trust/default.aspx and in-memory .NET assembly loads by w3wp.exe ([Kudelski Security, SharePoint (2026.7.24)](https://kudelskisecurity.com/research/widespread-exploitation-of-microsoft-sharepoint))
- [Source] XStream ConversionException in TeamCity logs, build agents whose names start with scan ([JetBrains, TeamCity follow-up (2026.8.7)](https://blog.jetbrains.com/teamcity/2026/08/cve-2026-63077-update/))
- [Source] Zimbra: shell characters in "Service status change" lines of zimbra.log ([CERT Polska, Zimbra (2026.8.17)](https://moje.cert.pl/komunikaty/2026/145/aktywnie-wykorzystywana-podatnosc-w-zimbra-collaboration-suite/))
- [Source] N-central: exceptionName in the body of POST /dms/services/ServerUI ([Lupovis, N-central (2026.11.12)](https://www.lupovis.io/blog/ncentral-4everable2shell-miners-on-live-servers))
- **Reducing false positives:** Attempts blocked by a patch are also logged, so judge success by file creation and child processes
- **ATT&CK:** T1190
- **Examples:** 2026.11.12 [N-able N-central 4EverAble2Shell (multiple countries)](../global/2026/INC-2026-1112-NABLE-NCENTRAL_EN.md), 2026.08.28 [JetBrains Cadence (Czech Republic)](../global/2026/INC-2026-0905-JETBRAINS-CADENCE_EN.md), 2026.08.17 [Zimbra mail server SNMP vulnerability CVE-2026-73570 mass exploitation (multiple countries)](../global/2026/INC-2026-0821-ZIMBRA-SNMP_EN.md), 2026.08.06 [Swiss Federal Office of Information Technology, Systems and Telecommunication BIT (SharePoint server, Switzerland)](../global/2026/INC-2026-0806-SWISS-BIT-SHAREPOINT_EN.md), 2026.07.22 [Companies using PTC Windchill/FlexPLM (Cl0p inferred, multiple countries)](../global/2026/INC-2026-0722-CLOP-PTC-WINDCHILL_EN.md), 2026.06.10 [Oracle PeopleSoft zero-day (CVE-2026-35273) mass exploitation (USA, etc.)](../global/2026/INC-2026-0610-ORACLE-PEOPLESOFT_EN.md)

### W7. VPN, firewall and virtualization management appliances

- **Logs:** Appliance event and audit logs. They can be erased on the box, so check the external syslog copy.
- [Source] Ivanti EPMM: requests with both /mifs/c/(app|aft)store/fob and =gPath ([Unit 42, Ivanti EPMM (2026.2.17)](https://unit42.paloaltonetworks.com/ivanti-cve-2026-1281-cve-2026-1340/))
- [Source] Ivanti Connect Secure: the URL path differs from the X-DSCGI-PATH header ([Volexity, Ivanti ICS (2026.10.13)](https://www.volexity.com/blog/2026/10/13/a-series-of-unauthenticated-events-chained-exploitation-of-ivanti-connect-secure-zero-days/))
- [Source] Cisco SD-WAN: "Accepted publickey for vmanage-admin" from an unknown IP in auth.log ([Cisco, SD-WAN advisory (2026.5.14)](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-sdwan-rpa2-v69WY2SW.html))
- [Source] vCenter: PUT /rest/appliance/access/ssh followed by local admin creation and SSH login ([Google GTIG, ARMORY CASTLE vSphere (2026.11.19)](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere))
- [Source] RecoverPoint: PUT /manager/text/deploy ([Google GTIG, RecoverPoint (2026.2.17)](https://cloud.google.com/blog/topics/threat-intelligence/unc6201-exploiting-dell-recoverpoint-zero-day))
- [Source] BeyondTrust: cmd, powershell or curl started from bomgar-scc ([Unit 42, BeyondTrust (2026.2.19)](https://unit42.paloaltonetworks.com/beyondtrust-cve-2026-1731/))
- **Reducing false positives:** Compare with management IPs in the asset inventory and approved work windows
- **ATT&CK:** T1190
- **Examples:** 2026.12.16 [Cisco Secure Firewall ASA/FTD zero-day CVE-2026-131524 (multiple countries)](../global/2026/INC-2026-1215-CISCO-ASA-FTD-ZERODAY_EN.md), 2026.10.15 [BeyondTrust → vCenter zero-day chain Armory Castle (multiple countries)](../global/2026/INC-2026-1015-ARMORY-CASTLE-VCENTER_EN.md), 2026.10.13 [Ivanti Connect Secure zero-day (multiple countries)](../global/2026/INC-2026-1013-IVANTI-ICS-ZERODAY_EN.md), 2026.05.14 [Cisco Catalyst SD-WAN vulnerability mass exploitation (multiple countries)](../global/2026/INC-2026-0514-CISCO-SDWAN_EN.md), 2026.02.17 [UNC6201 exploitation of Dell RecoverPoint for VMs zero-day (multiple countries)](../global/2026/INC-2026-0217-DELL-RECOVERPOINT_EN.md), 2026.02.12 [BeyondTrust remote support RCE mass exploitation CVE-2026-1731 (multiple countries)](../global/2026/INC-2026-0212-BEYONDTRUST_EN.md), 2026.01.29 [Ivanti EPMM zero-day CVE-2026-1281/1340 (multiple countries)](../global/2026/INC-2026-0129-IVANTI-EPMM_EN.md)

### W8. Automated attacks by AI agents (ARTEX and others)

- **Logs:** Web access logs, account creation logs, outbound traffic logs of servers
- [Source] Requests with artex in the User-Agent ([FBI IC3, ARTEX PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- [Source] Accounts created seconds apart, account names with consecutive numbers ([FBI IC3, ARTEX PSA (2026.12.5)](https://www.ic3.gov/PSA/2026/PSA261205))
- [Source] Check calls from servers to LLM APIs together with other suspicious activity ([FBI FLASH-20261113-001 (2026.11.13)](https://www.ic3.gov/csa/2026/261113.pdf))
- [Source] Attackers use residential proxies, so rate-limit by session rather than by IP ([Hunt.io, AI agents targeting aerospace (2026.12.21)](https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers))
- [Suggested] One session tries different attack types (injection, path traversal, upload) within an hour
- **Reducing false positives:** Compare with your own penetration test schedule and accounts. User-Agent is easy to change
- **ATT&CK:** T1190, T1595
- **Examples:** 2026.12.23 [ARTEX AI agents against US government and defense suppliers (USA)](../global/2026/INC-2026-1223-ARTEX-US-GOV-DEFENSE_EN.md), 2026.12.14 [Parking.sg (government parking app back office, Singapore)](../global/2026/INC-2026-1214-PARKING-SG_EN.md), 2026.11.13 [ARTEX AI intrusion campaign (multiple countries)](../global/2026/INC-2026-1113-ARTEX-FBI_EN.md), 2026.10.19 [Cairn AI agent web attacks (USA, Canada, Australia, Japan)](../global/2026/INC-2026-1019-CAIRN-AI-AGENT_EN.md), 2026.10.14 [16 financial sector companies](../Korea/2026/INC-2026-1014-FINANCE-16_EN.md)

## Use of accounts/keys

### A1. Credential stuffing and brute force

- **Logs:** Authentication logs (both success and failure), one-time code verification logs
- [Suggested] 20 or more different IDs fail from one IP or ASN in 10 minutes, with some successes mixed in
- [Suggested] Overall login failure rate is 3 times or more the average for the same weekday and hour
- [Suggested] 10 or more failed one-time code checks on one account
- **Reducing false positives:** For shared company or school IPs, judge by failures per ID
- **ATT&CK:** T1110
- **Examples:** 2026.12.22 [Watcha (왓챠) (OTT, gift purchases and TV login)](../Korea/2026/INC-2026-1222-WATCHA-GIFT_EN.md), 2026.12.22 [Wad (와드) (restaurant booking service CatchTable)](../Korea/2026/INC-2026-1222-CATCHTABLE_EN.md), 2026.11.12 [NHN Dooray (NHN두레이)](../Korea/2026/INC-2026-1112-NHN-DOORAY_EN.md), 2026.10.19 [Square Enix (Japan)](../global/2026/INC-2026-1019-SQUARE-ENIX_EN.md), 2026.06.30 [Macromill Embrain (마크로밀엠브레인; Panel Power)](../Korea/2026/INC-2026-0630-PANELPOWER_EN.md), 2026.03.12 [Samsung C&T (삼성물산; SSF Shop)](../Korea/2026/INC-2026-0312-SSF-SHOP_EN.md)

### A2. Misuse of admin and employee accounts

- **Logs:** Admin page login, lookup and download logs
- [Suggested] Member list downloaded within an hour of an admin login from a new country, ASN or device
- [Suggested] Login by a departed, dormant or default-password account
- [Suggested] One admin's daily lookups exceed the highest day of the last 30 days
- **Reducing false positives:** Judge business trips and new devices together with step-up authentication results
- **ATT&CK:** T1078
- **Examples:** 2026.12.22 [Wad (와드) (restaurant booking service CatchTable)](../Korea/2026/INC-2026-1222-CATCHTABLE_EN.md), 2026.12.19 [Babaground (바바그라운드) (travel platform Noneunbeop, 노는법)](../Korea/2026/INC-2026-1219-NONEUNBEOP_EN.md), 2026.12.09 [Seoul Integrated Health Promotion Program Support Group (서울시 통합건강증진사업지원단; website)](../Korea/2026/INC-2026-1209-SEOUL-HEALTH-SUPPORT_EN.md), 2026.12.07 [Korea Science Academy of KAIST (한국과학영재학교; academic system and campus messenger)](../Korea/2026/INC-2026-1207-KSA-ACADEMIC_EN.md), 2026.08.25 [Mecross (메크로스; integrated admin system)](../Korea/2026/INC-2026-0825-MECROSS_EN.md), 2026.07.11 [Newsystock (뉴지스탁)](../Korea/2026/INC-2026-0711-NEWSYSTOCK_EN.md)

### A3. Misuse of cloud access keys

- **Logs:** Cloud audit logs such as CloudTrail. S3 object reads are logged only if data events are turned on.
- [Source] The credentials are used outside your infrastructure after a GetCallerIdentity call ([StepSecurity, LiteLLM 1.107.0 (2026.10.21)](https://www.stepsecurity.io/blog/litellm-1-107-0-compromised-pypi-backdoored-wheels-credential-stealer))
- [Source] CreateAccessKey and UpdateAssumeRolePolicy calls, "AWS": "\*" in a trust policy ([StepSecurity, WFX Phantom (2026.11.12)](https://www.stepsecurity.io/blog/wfx-phantom-the-github-actions-secret-stealer))
- [Suggested] Calls with a key unused for 90 days or more, or a surge in GetObject calls by one key
- **Reducing false positives:** Pin source IPs for deployment and backup roles and exclude them
- **ATT&CK:** T1078.004
- **Examples:** 2026.12.29 [Neowiz (네오위즈) (Pmang game portal)](../Korea/2026/INC-2026-1229-NEOWIZ-PMANG_EN.md), 2026.12.25 [NAVER Cloud (네이버클라우드) (NKS Kubernetes service for public agencies)](../Korea/2026/INC-2026-1225-NAVER-CLOUD-GOV-NKS_EN.md), 2026.12.18 [Mobirix (모비릭스)](../Korea/2026/INC-2026-1218-MOBIRIX_EN.md), 2026.12.16 [GetSmart (겟스마트; corporate training platform admin site)](../Korea/2026/INC-2026-1216-GETSMART_EN.md), 2026.12.03 [Saltware (솔트웨어; FitCloud)](../Korea/2026/INC-2026-1203-SALTWARE_EN.md)

### A4. Reuse of API keys and session tokens

- **Logs:** Per-key call logs at the API gateway, session logs
- [Suggested] API key called from outside the IPs registered when it was issued
- [Suggested] One session token used at the same time from different IPs or User-Agents
- [Suggested] Search public repositories daily for your domains and key format
- **Reducing false positives:** Mobile networks change IPs often, so judge together with User-Agent
- **ATT&CK:** T1078, T1550
- **Examples:** 2026.12.27 [Toss Payments (토스페이먼츠) (PaynowBiz internal test merchant)](../Korea/2026/INC-2026-1227-TOSS-PAYMENTS-PAYNOWBIZ_EN.md), 2026.12.18 [Daou Technology (다우기술) (online store management Sabangnet)](../Korea/2026/INC-2026-1218-DAOU-SABANGNET_EN.md), 2026.12.12 [Woongjin Thinkbig (웅진씽크빅; Smart All)](../Korea/2026/INC-2026-1212-WOONGJIN-THINKBIG_EN.md), 2026.11.14 [28\~30 universities (rERP)](../Korea/2026/INC-2026-1114-UNIV-RERP_EN.md), 2026.07.28 [Melloming (멜로밍)](../Korea/2026/INC-2026-0728-MELLOMING_EN.md)

### A5. SSO and MFA takeover by voice phishing

- **Logs:** IdP (Okta, Entra) logs, mail and SaaS audit logs
- [Source] MFA reset, policy change or admin app access allowed from an anonymized IP ([Mandiant, ShinyHunters SaaS data theft (2026.1.31, Japanese edition)](https://cloud.google.com/blog/ja/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft?hl=ja))
- [Source] MFA enrollment notification mail deleted at once ([Mandiant, ShinyHunters SaaS data theft (2026.1.31, Japanese edition)](https://cloud.google.com/blog/ja/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft?hl=ja))
- [Source] One session opens 50 or more documents in 5 minutes in SharePoint, PowerShell in the User-Agent ([Mandiant, ShinyHunters SaaS data theft (2026.1.31, Japanese edition)](https://cloud.google.com/blog/ja/topics/threat-intelligence/expansion-shinyhunters-saas-data-theft?hl=ja))
- [Suggested] Login from a new device within 24 hours of an MFA re-enrollment handled by the help desk
- **Reducing false positives:** Compare with device replacement requests
- **ATT&CK:** T1566.004, T1078
- **Examples:** 2026.08.28 [McKesson (pharmaceutical distribution and healthcare IT, USA)](../global/2026/INC-2026-0828-MCKESSON_EN.md), 2026.08.06 [UNC6671 help desk voice phishing campaign (Wall Street hedge funds incl. Point72, USA)](../global/2026/INC-2026-0806-HEDGEFUND-VISHING_EN.md), 2026.03.18 [Aura (USA)](../global/2026/INC-2026-0318-AURA_EN.md), 2026.01.22 [Voice-phishing-linked SSO phishing kit campaign (multiple countries)](../global/2026/INC-2026-0122-VISHING-SSO-KIT_EN.md)

### A6. Misuse of VPN and remote access accounts

- **Logs:** VPN authentication logs, firewall configuration change logs, domain controller security logs
- [Source] VPN access from unexpected regions, lateral movement starting in the VPN address range ([AWS, AI-assisted FortiGate attacks (2026.2.20)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- [Source] Replication GUIDs in event 4662 (DCSync) ([AWS, AI-assisted FortiGate attacks (2026.2.20)](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale))
- [Source] Firewall rules added with logging off, use of RDP bookmarks with saved accounts ([CERT Polska, energy sector incident report (2026.1.30)](https://cert.pl/en/uploads/docs/CERT_Polska_Energy_Sector_Incident_Report_2025.pdf))
- [Source] Review every firewall and VPN user and look for unknown REST API keys ([FBI and USSS, FortiBleed joint advisory (2026.10.6)](https://www.ic3.gov/CSA/2026/261006.pdf))
- [Suggested] Successful VPN login without MFA
- **Reducing false positives:** Compare with the list of remote and overseas workers
- **ATT&CK:** T1078, T1133
- **Examples:** 2026.11.18 [Osaki Electric (smart meter manufacturer, Japan)](../global/2026/INC-2026-1118-OSAKI-ELECTRIC_EN.md), 2026.10.15 [Douzone Bizon (더존비즈온)](../Korea/2026/INC-2026-1015-DOUZONE_EN.md), 2026.06.13 [FortiBleed FortiGate account theft (194 countries)](../global/2026/INC-2026-0613-FORTIBLEED_EN.md), 2026.02.20 [AI-assisted mass intrusion into 600+ FortiGate devices (55 countries)](../global/2026/INC-2026-0220-FORTIGATE-AI_EN.md), 2026.01.24 [Polish renewable energy plants and combined heat and power plants (Poland)](../global/2026/INC-2026-0124-POLAND-ENERGY_EN.md)

## Via vendor/cloud

### C1. Ransomware through maintenance and remote management paths

- **Logs:** Remote access logs, software installation records, RMM command history
- [Source] AnyDesk or Chrome Remote Desktop installed after RDP access, 7-Zip compression, exfiltration with MEGASync ([Huntress, NightSpire (2026.4.7)](https://www.huntress.com/blog/nightspire-ransomware))
- [Source] ScreenConnect Run Command history and extension installs. Check them even without an alert ([BleepingComputer, ScreenConnect attacks on MSPs (2026.11.11)](https://bleepingcomputer.com/news/security/active-screenconnect-attacks-breach-msps-impact-dozens-of-organizations))
- [Suggested] A maintenance account connects outside the approved window or to a server not in the request
- **Reducing false positives:** Keep a list of approved remote tools and installer hashes
- **ATT&CK:** T1199, T1219
- **Examples:** 2026.12.08 [136 medical institutions](../Korea/2026/INC-2026-1208-HOSPITALS-136_EN.md), 2026.11.11 [MSPs via ConnectWise ScreenConnect (multiple countries)](../global/2026/INC-2026-1111-SCREENCONNECT-MSP_EN.md), 2026.09.11 [Digital Agency Government Solution Service (GSS) (Japan)](../global/2026/INC-2026-0911-JP-DIGITAL-AGENCY_EN.md), 2026.02.13 [Nippon Medical School Musashi Kosugi Hospital (Japan)](../global/2026/INC-2026-0213-NMS-MUSASHIKOSUGI_EN.md)

### C2. Abuse of SaaS integrations and OAuth tokens

- **Logs:** Entra service principal sign-in and audit logs, SaaS access logs, data warehouse query logs
- [Source] A service principal signs in from outside the vendor's usual addresses ([Huntress, ConnectWise backup app (updated 2026.10.19)](https://www.huntress.com/blog/vendor-credential-enables-unauthorized-access))
- [Source] Add service principal credentials, Add member to role and Update application records ([Huntress, ConnectWise backup app (updated 2026.10.19)](https://www.huntress.com/blog/vendor-credential-enables-unauthorized-access))
- [Suggested] Reads or exports by one integration are 5 times or more the usual volume
- [Suggested] An integration unused for 90 days is used again
- **Reducing false positives:** If the vendor publishes its source IPs, put them on an allowlist
- **ATT&CK:** T1199, T1528
- **Examples:** 2026.12.12 [Air Premia (에어프레미아; Mixpanel)](../Korea/2026/INC-2026-1212-AIR-PREMIA-MIXPANEL_EN.md), 2026.10.17 [ConnectWise Cloud Backup → M365 tenants (multiple countries)](../global/2026/INC-2026-1017-CONNECTWISE-CLOUD-BACKUP_EN.md), 2026.06.17 [Salesforce data theft via Klue (LastPass, BeyondTrust, etc., Canada and USA)](../global/2026/INC-2026-0617-KLUE-SALESFORCE_EN.md), 2026.04.19 [Vercel (USA)](../global/2026/INC-2026-0419-VERCEL_EN.md), 2026.04.11 [Rockstar Games (USA)](../global/2026/INC-2026-0411-ROCKSTAR-GAMES_EN.md), 2026.04.07 [Customers integrated with Anodot (multiple countries)](../global/2026/INC-2026-0407-ANODOT-SAAS_EN.md)

### C3. Tampered external scripts and CDNs (payment and login pages)

- **Logs:** CSP violation reports, hash records of external scripts, browser traffic records
- [Source] WebRTC connection on a payment page ([Report URI, UserWay (2026.12.17)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/))
- [Source] Check by content, not file name. Genuine jQuery is about 90KB while the loader is about 12KB ([Guardio Labs, PartyLine (2026.12.24)](https://guard.io/labs/partyline---the-card-skimming-crew-behind-papercut-on-300-payment-pages))
- [Suggested] Compare hashes of external scripts on payment and login pages every hour
- [Suggested] A host never seen before in CSP connect-src violation reports
- **Reducing false positives:** Compare scheduled vendor releases with their release notices
- **ATT&CK:** T1195.002, T1059.007
- **Examples:** 2026.12.24 [PartyLine payment-page card skimming (eight countries)](../global/2026/INC-2026-1224-PARTYLINE-SKIMMER_EN.md), 2026.12.17 [UserWay (web accessibility widget, USA)](../global/2026/INC-2026-1217-USERWAY-WIDGET_EN.md), 2026.11.24 [TokenPost (토큰포스트; virtual asset media website)](../Korea/2026/INC-2026-1124-TOKENPOST_EN.md), 2026.10.29 [Polymarket (prediction market, via external script DebugBear, USA)](../global/2026/INC-2026-1029-POLYMARKET-DEBUGBEAR_EN.md), 2026.10.23 [Simpol (심폴; plant specialty shopping mall)](../Korea/2026/INC-2026-1023-SIMPOL_EN.md), 2026.10.23 [Good Smile Company (Japan)](../global/2026/INC-2026-1023-GOOD-SMILE_EN.md)

### C4. Development supply chain (packages, CI, AI coding tools)

- **Logs:** CI run logs, package lock files, EDR on developer PCs, GitHub audit logs
- [Source] A process chain of npm, node and bun, and access to 169.254.169.254 by node or bun ([Microsoft, Red Hat npm Miasma (2026.6.2)](https://microsoft.com/en-us/security/blog/2026/06/02/preinstall-persistence-inside-red-hat-npm-miasma-credential-stealing-campaign))
- [Source] .claude, .cursor, .vscode/tasks.json or .github/setup.js suddenly appearing in a repository ([StepSecurity, Miasma on GitHub (2026.6.5)](https://www.stepsecurity.io/blog/miasma-worm-hits-microsoft-again-azure-functions-action-and-72-other-repositories-disabled-after-supply-chain-attack-targeting-ai-coding-agents))
- [Source] Gaps in Actions run numbers are traces of runs deleted after execution ([StepSecurity, WFX Phantom (2026.11.12)](https://www.stepsecurity.io/blog/wfx-phantom-the-github-actions-secret-stealer))
- [Source] Remove the gh-token-monitor service before revoking tokens. It wipes the home folder when it detects revocation ([Snyk, TanStack (2026.5.11)](https://snyk.io/blog/tanstack-npm-packages-compromised))
- [Suggested] Compare package versions in the IOC file with lock files and build images
- **Reducing false positives:** If the team uses AI coding tool settings, exclude approved commits
- **ATT&CK:** T1195.001, T1195.002
- **Examples:** 2026.11.12 [wfx-loot credential theft across GitHub repositories (many countries)](../global/2026/INC-2026-1112-WFX-LOOT-GITHUB_EN.md), 2026.10.21 [LiteLLM supply chain PyPI/Docker (multiple countries)](../global/2026/INC-2026-1021-LITELLM-SUPPLY-CHAIN_EN.md), 2026.06.05 [73 Microsoft GitHub repositories (Miasma worm, USA)](../global/2026/INC-2026-0605-MICROSOFT-GITHUB-MIASMA_EN.md), 2026.06.01 [Red Hat npm packages (@redhat-cloud-services, Miasma worm, USA)](../global/2026/INC-2026-0601-REDHAT-NPM-MIASMA_EN.md), 2026.05.11 [TanStack and Nx Console chained supply chain attacks (TeamPCP, multiple countries)](../global/2026/INC-2026-0511-TANSTACK-SUPPLY-CHAIN_EN.md), 2026.03.19 [TeamPCP Trivy/GitHub Actions supply chain attack (multiple countries)](../global/2026/INC-2026-0319-TEAMPCP-TRIVY_EN.md)

### C5. Breach at a contractor (leaves no trace in your logs)

- **Logs:** Contractor integration account and API call logs, access records provided by the contractor
- [Suggested] Call times, volume or source IP of a contractor integration account leave the baseline
- [Suggested] Plant fake customers (canaries) in contracted data and watch for contacts to their details
- [Suggested] Calls with accounts or keys of a former contractor, no destruction certificate after the contract ends
- **Reducing false positives:** Agree with the contractor to keep canary customers out of real mailings
- **ATT&CK:** T1199
- **Examples:** 2026.12.27 [A Twosome Place (투썸플레이스) (via LG CNS HR support service G-CSS)](../Korea/2026/INC-2026-1227-LGCNS-GCSS-TWOSOME_EN.md), 2026.12.22 [TYPICA (티피카) (green coffee trading platform, via former vendor Agileware)](../Korea/2026/INC-2026-1222-TYPICA-AGILEWARE_EN.md), 2026.12.07 [Happy ICT (행복ICT; Sejong Local Food outsourced)](../Korea/2026/INC-2026-1207-HAENGBOK-ICT_EN.md), 2026.11.26 [Cyberstep (Toreba, Japan)](../global/2026/INC-2026-1126-CYBERSTEP-TOREBA_EN.md), 2026.10.18 [HYBE (하이브)](../Korea/2026/INC-2026-1018-HYBE_EN.md)

## Common after entry (also for incidents with an undisclosed path)

### P1. Bulk database reads, dumps and exfiltration

- **Logs:** Database audit logs, server process logs, outbound volume at the firewall
- [Suggested] Rows read per day by a web service account exceed the highest day of the last 30 days
- [Suggested] mysqldump, bcp, expdp or 7z run on database or web servers
- [Suggested] 1GB or more sent from a server to external object storage or file sharing
- [Source] A script that collects data into a shared network folder by host name ([AWS, Interlock and Cisco FMC (2026.3.18)](https://aws.amazon.com/blogs/security/amazon-threat-intelligence-teams-identify-interlock-ransomware-campaign-targeting-enterprise-firewalls/))
- **Reducing false positives:** Pin account, destination and time for nightly backups and exclude them
- **ATT&CK:** T1005, T1567
- **Examples:** 2026.12.09 [Seoul Integrated Health Promotion Program Support Group (서울시 통합건강증진사업지원단; website)](../Korea/2026/INC-2026-1209-SEOUL-HEALTH-SUPPORT_EN.md), 2026.10.06 [Yoido Full Gospel Church (여의도순복음교회; ERP and congregant information)](../Korea/2026/INC-2026-1006-YOIDO-FGC_EN.md), 2026.09.24 [Malgeun Soft (맑은소프트; education LMS)](../Korea/2026/INC-2026-0924-MALGNSOFT-LMS_EN.md), 2026.03.18 [Interlock ransomware exploiting Cisco Secure FMC zero-day CVE-2026-20131 (multiple countries)](../global/2026/INC-2026-0318-CISCO-FMC-INTERLOCK_EN.md)

### P2. Ransomware precursors

- **Logs:** Sysmon, service creation (7045, 4697), scheduled tasks, registry
- [Source] fDenyTSConnections set to 0, an allow rule for 3389 added, vssadmin delete shadows ([Trend Micro, Crypto24 (2025.8.14)](https://www.trendaisecurity.com/en-us/resources-insights/trendai-security-blog/crypto24-ransomware-stealth-attacks))
- [Source] RDP login to a DC, PsExec, LSASS dump, copy of ntds.dit created ([CERT Polska, energy sector incident report (2026.1.30)](https://cert.pl/en/uploads/docs/CERT_Polska_Energy_Sector_Incident_Report_2025.pdf))
- [Source] MSBuild.exe runs project.xml under C:\ProgramData\DeviceHealth\_\* ([Huntress, NemesIIS analysis (updated 2026.12.15)](https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet))
- [Suggested] Login to the backup server console and deletion of backup jobs
- **Reducing false positives:** Exclude IT automation tools by signature and running account
- **ATT&CK:** T1486, T1490
- **Examples:** 2026.12.08 [136 medical institutions](../Korea/2026/INC-2026-1208-HOSPITALS-136_EN.md), 2026.12.06 [LG Energy Solution (LG에너지솔루션)](../Korea/2026/INC-2026-1206-LG-ENERGY-SOLUTION_EN.md), 2026.04.08 [Action Power (액션파워; Daglo)](../Korea/2026/INC-2026-0408-DAGLO_EN.md), 2026.01.27 [Chonnam National University Hospital (전남대학교병원)](../Korea/2026/INC-2026-0127-CNUH_EN.md), 2026.01.24 [Polish renewable energy plants and combined heat and power plants (Poland)](../global/2026/INC-2026-0124-POLAND-ENERGY_EN.md)

### P3. Long-hidden backdoors and log deletion

- **Logs:** Volume of syslog received, cron and systemd changes, SSH key files
- [Source] A syslog gap lasting exactly one session is a strong sign of log tampering ([Google GTIG, ARMORY CASTLE BeyondTrust (2026.10.15)](https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-beyondtrust))
- [Source] Logs emptied to 0 to 2 bytes, unknown keys in authorized\_keys ([Cisco Talos, UAT-8616 (2026.2.25)](https://blog.talosintelligence.com/uat-8616-sd-wan/))
- [Suggested] Alert within an hour when logs from an appliance or server drop to zero
- [Suggested] Compare new files in web roots, cron and systemd with the deployment history every day
- **Reducing false positives:** Exclude scheduled restarts and log rotation
- **ATT&CK:** T1070, T1098.004
- **Examples:** 2026.12.04 [Jeolse Robot (절세로봇; tax management service operations server)](../Korea/2026/INC-2026-1204-JEOLSE-ROBOT_EN.md), 2026.10.15 [BeyondTrust → vCenter zero-day chain Armory Castle (multiple countries)](../global/2026/INC-2026-1015-ARMORY-CASTLE-VCENTER_EN.md), 2026.07.11 [Newsystock (뉴지스탁)](../Korea/2026/INC-2026-0711-NEWSYSTOCK_EN.md), 2026.06.15 [China-linked UNC6508 compromise of REDCap research servers (USA and Canada)](../global/2026/INC-2026-0615-UNC6508-REDCAP_EN.md), 2026.05.14 [Cisco Catalyst SD-WAN vulnerability mass exploitation (multiple countries)](../global/2026/INC-2026-0514-CISCO-SDWAN_EN.md)

## Extra items for game companies

### G1. Tampered launchers, patchers and update channels

- **Logs:** Change logs of CDN origin objects, launcher telemetry, a check tool for player PCs
- [Suggested] JS or patch files at the CDN origin change outside release times or differ from the release manifest hash
- [Source] k2f\_chan string in debug.log of the NIKKE launcher ([BleepingComputer, NIKKE launcher (2026.11.4)](https://www.bleepingcomputer.com/news/security/nikke-pc-game-launcher-hacked-to-spread-remote-access-data-stealing-malware/))
- [Source] .log files over about 50KB in the launcher log folder that start with LuaJIT bytecode (1B 4C 4A 01) ([Bitdefender Labs, NIKKE launcher (2026.11.12)](https://www.bitdefender.com/en-us/blog/labs/nikke-game-launcher-malware))
- [Source] A process that is not a browser opens Login Data or Local State ([Bitdefender Labs, NIKKE launcher (2026.11.12)](https://www.bitdefender.com/en-us/blog/labs/nikke-game-launcher-malware))
- [Source] Malware delivered as an update recreates the DaouSupport account and remote desktop every 30 minutes ([DaouOffice notice (2026.11.17, Korean)](https://daouoffice.com/edm/messenger-security.html))
- [Suggested] Expiry date or owner change of external domains the service refers to
- **Reducing false positives:** The embedded browser and Lua in the launcher are normal, so separate by contacted domain and file hash
- **ATT&CK:** T1195.002
- **Examples:** 2026.12.14 [DEUTZ (SerDia engine diagnostic software updates, Germany)](../global/2026/INC-2026-1214-DEUTZ-SERDIA_EN.md), 2026.11.17 [Daou Tech (다우기술; Daou Office)](../Korea/2026/INC-2026-1117-DAOU-OFFICE_EN.md), 2026.11.03 [Goddess of Victory: NIKKE PC launcher (승리의 여신: 니케)](../Korea/2026/INC-2026-1103-NIKKE-LAUNCHER_EN.md), 2026.05.05 [DAEMON Tools installer tampering (AVB Disc Soft, multiple countries)](../global/2026/INC-2026-0505-DAEMON-TOOLS_EN.md)

### G2. Abuse of GM tools and game server management functions

- **Logs:** GM tool and item grant logs, game server management API logs, original client IP at the gateway
- [Suggested] X-Forwarded-For of a GM tool request differs from the actual connecting IP
- [Suggested] Currency grants or account lookups in the GM tool outside working hours or without an approval number
- [Suggested] Server functions that clients should never see are called from a player session
- [Suggested] Login from a new IP and data export in the console of an external game server service (BaaS)
- **Reducing false positives:** Compare with maintenance and compensation schedules
- **ATT&CK:** T1190, T1078
- **Examples:** 2026.12.18 [Webzen (웹젠; MU Monarch operations server, external contractor)](../Korea/2026/INC-2026-1218-WEBZEN-MU-MONARCH_EN.md), 2026.12.17 [Nimblebites (님블바이츠; Super-B)](../Korea/2026/INC-2026-1217-NIMBLEBITES-SUPERB_EN.md), 2026.11.26 [TheBackend (뒤끝; game server BaaS)](../Korea/2026/INC-2026-1126-THEBACKEND_EN.md), 2026.11.12 [Newgem Studio (뉴젬스튜디오; TBH: Taskbar Hero)](../Korea/2026/INC-2026-1112-NEWGEMS-TBH_EN.md), 2026.11.07 [Signal Talk (Maru-Jan, Japan)](../global/2026/INC-2026-1107-SIGNALTALK_EN.md)
