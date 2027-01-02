# [Incident Record] LG Energy Solution (LG에너지솔루션)

> Summary: 15 plants halted for about 87 hours. External attack, path undisclosed (3.7).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1206-LG-ENERGY-SOLUTION |
| Target | LG Energy Solution |
| Category | Domestic |
| Occurred | 12.6 |
| Disclosed | 12.6 |
| Type | Suspected ransomware |
| Damage | 15 plants halted for about 87 hours |
| Cause | External attack, path undisclosed (3.7) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Inferred] |
| Record Date | 2027-01-02 |

## 1. Incident Overview (Report 3.7 LG Energy Solution (production halt and chain breaches across LG affiliates))

- **Damage [Official]:**
  - Early morning of December 6: External attack confirmed
  - Around 7 a.m. on December 6 (about 2 hours 30 minutes later): Domestic and overseas networks fully cut off, then reported to KISA. 12 production subsidiaries in 6 countries, 15 production facilities halted
  - 10 p.m. on December 9: All 15 sites restarted (about 87 hours)
  - December 11: LG CNS's CEO informed employees by email of protective measures, security checks and phased recovery. No new announcement on the intrusion path or scope of damage [Reported]
  Per the regulatory disclosure, revenue of the halted production areas is KRW 7.6616 trillion (32.4% of 2025 consolidated revenue); this is the annual revenue of those sites, not the actual loss.
- **Company position [Official]:** It said it blocked the malware before it ran, so no direct damage such as technology theft or loss of plant control was confirmed, and the actual loss is still hard to calculate.
- **Attack type [Inferred]:** Believed to be ransomware. The intrusion path, attacking group, whether data was encrypted/exfiltrated, and whether the production control network (OT) was penetrated have all not been disclosed, and no ransomware group had made a claim as of December 10.
- **Breaches at LG affiliates on the same day [Official]:**
  - December 6, LG CNS: Found signs of a suspected breach in the cloud PC (VDI) environment used by some affiliates, isolated it and reported to KISA. It said no leak of personal or customer data was confirmed.
  - December 8, LG Electronics: Reported.
  - LG Display: Detected and blocked external access attempts (reported).
- **Government investigation [Official]:** A public-private joint investigation team formed for the three companies LG CNS, LG Energy Solution and LG Electronics (December 11)
  - The Ministry of Science and ICT (MSIT) incident investigation review committee judged it a serious incident and announced that the breaches at the three companies are related.
  - The Korean National Police Agency's National Office of Investigation cyber terror investigation unit also moved to a formal investigation.
  - Report dates: LG CNS and LG Energy Solution December 6, LG Electronics December 8.
- **Linkage [Unconfirmed]:** Whether the LG CNS cloud PC environment was the common intrusion path, and whether LG Energy Solution used that environment, have not been confirmed. The order and path of intrusion await the investigation results.
- **Earlier breaches:**
  - November 2025 [outside period]: Ransomware group Akira claimed theft of data from one overseas plant, and the company admitted partial exfiltration.
  - November 27, 2026: Unauthorized external access to the customer account management system (VARS) leaked employees' names, departments, company emails and extension numbers (company notice). That it was done by forging/tampering with API call information is at the level of media reports.
  - December 3: Employees were notified.
  The link between the November 27 case and the December 6 incident has not been confirmed.
- **Lessons:**
  1. Preemptive blocking reduced damage, but if the business network (IT) and production control network (OT) are bound into the same blocking scope, a network cutoff directly becomes a production halt.
  2. Group-shared IT infrastructure (cloud PCs, shared account systems) is a single point of failure (SPOF) that spreads to multiple affiliates when one is breached.
  3. Even small amounts of employee data are abused for spear phishing and admin account takeover, so account protection must be strengthened right after a leak.

### Downstream/chain impact and follow-up notices

- 12.7: The Spring Hill, Tennessee plant of GM joint venture Ultium Cells restarted, but the Ohio plant's restart was delayed pending safety checks. [Reported]
- 12.14: LG CNS announced that a follow-up investigation found signs of unauthorized outside access to a system managing personal data. Names, employee numbers and virtual machine (VM) information of current and former employees and partner staff may have leaked. [Reported]
- 12.17: LG CNS, LG Energy Solution, LG Electronics and LG Chem reportedly found signs of employee portal ID leaks on 12.15~16 and reported to the PIPC. The causal link to the cloud PC breach is under investigation. [Reported]
- 12.28–2027.1.1: LG CNS, LG Energy Solution, LG Electronics and LG Chem found that some job applicants' data may have leaked and are notifying them in turn. It stems from the breached cloud PC service run by an outside provider and covers names, education and careers. No actual leak is confirmed. [Reported]

## 2. Attack Techniques

- The Ochang plant control center (FMCC) is networked with overseas plants, so when it was cut off 15 sites stopped simultaneously [Reported] ([ZDNet Korea (지디넷코리아), [K-manufacturing shutdown (Part 1)] IT and OT organizations don't know each other (2026.12.8)](https://zdnet.co.kr/view?no=20261208123910))
- After the suspected breach, LG CNS suspended affiliate employees' access to cloud PCs (VDI) [Reported] ([Digital Today (디지털투데이) (Japanese edition), LG CNS and NHN Cloud announce breaches in succession (2026.12.7)](https://www.digitaltoday.co.kr/jp/view/135944/lg-cns-nhn-cloud-hack-cloud-pc-container-breaches))
- LG Electronics, LG Innotek and LG Display restricted access to some servers and cloud PCs, concerned about spread via group-shared IT infrastructure [Reported] ([BizWatch (비즈워치), LG Energy Solution plants stopped for 87 hours… the warning left by a 'hacking shutdown' (2026.12.10)](https://news.bizwatch.co.kr/article/industry/2026/12/10/0010))
- LG CNS's VDI management solution is also deployed at LG Uplus, LG Display and LG Chem (citing sustainability report) [Reported] ([MTN, Cyberattack hits LG affiliates… government launches investigation, integrated security system put to the test (2026.12.11)](https://news.mtn.co.kr/article/2026121116150730155))
- Experts consider state backing unlikely, as this is not the type that quietly steals core technology [Inferred] ([MTN, Cyberattack hits LG affiliates… government launches investigation, integrated security system put to the test (2026.12.11)](https://news.mtn.co.kr/article/2026121116150730155))
- Experts raised concern that replacing infected virtual PCs could erase intrusion traces [Inferred] ([MTN, Cyberattack hits LG affiliates… government launches investigation, integrated security system put to the test (2026.12.11)](https://news.mtn.co.kr/article/2026121116150730155))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Byline Network article on LG Group breach (12.7); Yonhap News Roundup 3rd report (12.7), shift to formal police investigation (12.9), public-private joint investigation team (12.10); Bizhankook 12.9 article; MTN 'LG/Samsung VDI' article (12.12); The Record and BleepingComputer search; SOCRadar ransomware victim list (only the 2025 Akira case found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing access paths to affiliate-shared cloud PCs (VDI) and shared accounts. (based on inferred path)
- **Network segmentation:** Split blocking scopes so that cutting off the business network does not spread into a production control network (OT) halt.

## References

- BleepingComputer, LG Energy Solution cyberattack (2026.12.7): https://www.bleepingcomputer.com/news/security/lg-energy-solution-cyberattack-disrupts-global-production/
- Dailysecu (데일리시큐), LG Energy Solution hacked again after 9 days (2026.12.7): https://www.dailysecu.com/news/articleView.html?idxno=210018
- Bizhankook (비즈한국), LG Energy Solution ransomware (2026.12.9): https://bizhankook.com/articles/lg-energy-solution-triple-breach.html
- News1 (뉴스1), LG Energy Solution public-private joint investigation team (2026.12.10): https://www.news1.kr/it-science/security-hacking/6383296
- ZDNet Korea, [K-manufacturing shutdown (Part 1)] IT and OT organizations don't know each other (2026.12.8): https://zdnet.co.kr/view?no=20261208123910
- Digital Today (Japanese edition), LG CNS and NHN Cloud announce breaches in succession (2026.12.7): https://www.digitaltoday.co.kr/jp/view/135944/lg-cns-nhn-cloud-hack-cloud-pc-container-breaches
- BizWatch, LG Energy Solution plants stopped for 87 hours… the warning left by a 'hacking shutdown' (2026.12.10): https://news.bizwatch.co.kr/article/industry/2026/12/10/0010
- MTN, Cyberattack hits LG affiliates… government launches investigation, integrated security system put to the test (2026.12.11): https://news.mtn.co.kr/article/2026121116150730155
- Electric Vehicles, LG Energy Solution Restarts 7 U.S. Battery Plants After Cyberattack Halt (2026.12.7): https://eletric-vehicles.com/lg-energy-solution/lg-energy-solution-restarts-7-u-s-battery-plants-after-cyberattack-halt/
- Korea JoongAng Daily (코리아중앙데일리), Tesla, GM face possible battery supply disruption as LG Energy Solution plants go offline (2026.12.7): https://www.koreajoongangdaily.com/business/tesla-gm-face-possible-battery-supply-disruption-as-lg-energy-solution-plants-go-offline/13009898
- THE ELEC (디일렉), LG CNS confirms possible personal data leak in hack (2026.12.14): https://www.thelec.kr/news/articleView.html?idxno=66774
- Newsspace (뉴스스페이스), LG, which said 'no leak confirmed', ends up with 4 affiliates reporting to PIPC… employee portal IDs leaked (2026.12.17): https://www.newsspace.kr/news/article.html?no=17469
- Naeoe Economic TV, possible data leak at LG Energy Solution (2027.1.1): https://www.nbntv.co.kr/news/articleView.html?idxno=4030084
- Boannews, more possible leaks at LG CNS (2026.12.31): https://www.boannews.com/news/articleView.html?idxno=148384

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
