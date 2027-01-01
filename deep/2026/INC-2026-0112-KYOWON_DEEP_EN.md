# [Deep Analysis] Kyowon Group (교원그룹) Ransomware (via exposed server, about 600 virtual servers)

> Incident record: [INC-2026-0112-KYOWON](../../Korea/2026/INC-2026-0112-KYOWON_EN.md) · Written as of 2026-12-15

| Field | Value |
|---|---|
| Impact Scale | Large (about 600 of about 800 servers infected, all virtual servers; 8+ services disrupted) |
| Attack Cost | Low (inferred) (based on 1 report that entry was via an exposed server with open external ports) |
| Evidence Level | Medium: damage and timeline from multiple reports of investigation team findings. Intrusion path from 1 report citing the KISA filing; original could not be opened |
| Threat Actor | Unknown. Ransomware family and group name undisclosed |

Evidence tags: [Official] announcements by the affected organization or authorities; [Reported] facts observed in media reports and security vendor reports; [Claimed] claims by the attacker or third parties (unverified); [Inferred] judgment of a source or of this document. Impact scale and evidence level are recorded separately.

## 1. Key Findings

**Confirmed**
- Around 8 a.m. on 1.10, anomalies were identified in some internal systems [Reported] (Byline Network (바이라인네트워크), Money Today (머니투데이), Boannews (보안뉴스)).
- The company announced that it "became aware of signs of a breach presumed to be ransomware in some systems" [Official] (company notice as reported by Boannews).
- The investigation team assessed the infection scope as about 600 virtual servers out of about 800 servers [Reported] (Boannews, Money Today).
- 8 or more major services, including the sales management system and website, went down [Reported] (Boannews).
- Malicious files used in the attack, such as web shells, and attacker IPs were secured and analyzed [Reported] (Boannews).
- No signs of infection were found on the backup servers [Reported] (Boannews).
- The leak volume confirmed by the investigation team was about 2GB, about 3% of the 80GB initially reported [Reported] (Money Today).

**Unconfirmed**
- The type of exposed server, open ports/services and exploited vulnerability were not disclosed.
- The 'exposed server with open external ports' path comes from 1 Asia Economy (아시아경제) article (republished on Daum) citing the KISA filing [Reported]. The original could not be opened in this work, and the other 4 articles opened do not mention the path.
- Whether the 2GB leaked contains customer data has not been determined [Reported] (Money Today).
- The ransomware family, attack group and ransom amount were not disclosed [Reported] (Boannews).
- As of the Boannews 1.12 article, threats were "not officially confirmed" [Reported]. Asia Economy reported that threatening acts were noted in the KISA filing [Reported] (cited in Chapter 2 of the incident record).

**This document's assessment**
- The infection spread from one exposed server to 600 virtual servers across the affiliates. This implies weak network segmentation between affiliates and weak separation of the virtualization management domain [Inferred].
- Simultaneous encryption of 600 servers is the pattern seen when hypervisor or virtualization management console privileges are seized, not individual VMs [Inferred].
- The confirmed web shells raise the likelihood that the exposed server was a web service. A remote access port (RDP, etc.) cannot be ruled out either [Inferred].
- Recovery appears to have been possible because the backups survived. This was the control that worked best in this incident [Inferred].

## 2. Timeline

- **Around 08:00 on 1.10:** Anomalies identified in some internal systems; internal network isolated and access blocked [Reported] (Byline Network)
- **Around 21:00 on 1.10:** Breach reported to KISA and investigative authorities [Reported] (Money Today, Boannews)
- **1.12:** Notice on website and mobile app. Access outages at the Kyowon Group website, Kyowon Life, Red Pen (빨간펜), etc. [Reported] (Boannews)
- **1.12 afternoon:** Signs of external leak confirmed; additional report to KISA [Reported] (Byline Network, Money Today)
- **1.13:** Reported to the PIPC [Reported] (Boannews; Money Today gives 1.12 afternoon)
- **1.14:** Investigation team's assessment of impact on 600 servers and 8+ services reported [Reported] (Boannews)
- **2.8:** Correction of leak volume from 80GB to 2GB reported [Reported] (Money Today)

Detection delay: The time of initial intrusion has not been disclosed, so the dwell time is unknown.

## 3. Attack Techniques

| Stage | Description | ATT&CK | Evidence |
|---|---|---|---|
| Initial access | Entry via an internet-exposed server with open external ports | T1190 or T1133 | [Reported] Asia Economy (could not be opened) |
| Persistence | Malicious files such as web shells installed | T1505.003 | [Reported] Boannews |
| Lateral movement | Spread across the group via the network linking affiliates | T1021 | [Reported] Asia Economy (could not be opened) |
| Defense evasion | Some logs deleted | T1070 | [Reported] Byline Network |
| Exfiltration | Data movement larger than business traffic at a certain point, about 2GB | T1041 | [Reported] Byline Network, Money Today |
| Impact | About 600 virtual servers encrypted; internal authentication and management system KSS halted | T1486, T1489 | [Reported] Boannews, Asia Economy |

- Byline Network described the traffic as "traffic that can be interpreted as data actually being transferred, not merely access or scanning" [Reported].
- The log deletion was reported as "some records were deleted, as is characteristic of ransomware attacks" [Reported] (Byline Network).
- The 80GB figure resulted from the firewall recording cumulative traffic for the same IP, which Kyowon mistook for individual values and summed [Reported] (Money Today: "the figure was overcalculated by about 40 times").
- No source specified ATT&CK techniques. The T1190 in the incident record is also an inferred mapping, and the rest of the table is all this document's mapping. If the exposed service was remote access, T1133 is correct.

## 4. Threat Actor

- The attack group and ransomware family were not disclosed [Reported] (Boannews, Money Today).
- Whether it was posted on a dark web leak site could not be confirmed in the sources opened this time.
- No source gave grounds for attribution, so this document makes no attribution either.

## 5. Impact

- Servers: about 600 virtual servers infected out of about 800 in total [Reported] (Boannews, Money Today)
- Services: 8 or more disrupted, including the sales management system and website [Reported] (Boannews)
- Leak volume: 80GB initially reported; about 2GB on the investigation team's reanalysis [Reported] (Money Today)
- User numbers differ by source [Reported]:
  - Boannews: estimated 9.6 million users of affected services (including duplicates). 13 million across all 8 affiliates; 5.54 million after deduplication
  - Money Today: about 5.54 million initially reported. May decrease, as it includes Kyowon Tour members with no actual damage
- Kyowon Tour used a separate data server and showed no traces of intrusion [Reported] (Money Today).
- For minor members only names were stored in the system, so damage was expected to be limited [Reported] (Money Today).
- The possibility of a financial information (account, card) leak was raised, and the presidential office (Cheong Wa Dae) reportedly received daily briefings from the investigation team [Reported] (Money Today).
- It was reported that the final investigation could take as long as a year [Reported] (Money Today).

Differences from the incident record:
- The 'Cause' in the incident record table and the summary still read "intrusion path undisclosed; malicious files such as web shells under analysis". The report's Chapter 2 table has changed to "intrusion via exposed server with open ports; spread through the affiliate network".
- The incident record gives 1.13 for the PIPC report. Money Today writes that the company reported again to KISA and the PIPC on the afternoon of 1.12. Byline Network (1.13 article) said the PIPC had not yet been notified as of that time.

## 6. Detection and Prevention Recommendations

**Development**
- Block upload and file-write paths of internet-exposed web services, leaving no place to drop web shells.
- Ensure web server accounts do not hold credentials to connect to other servers on the internal network.

**Operations**
- Regularly scan the entire group IP range from outside and reconcile the list of open ports with the asset inventory. An open port missing from the inventory was likely this incident's path.
- Do not expose remote access ports (RDP, SSH) directly to the internet; place them behind VPN and MFA.
- Put hypervisors and virtualization management consoles on a separate management network and block access from the general server network.
- Narrow connections between affiliates with firewall rules that allow only necessary ports.
- Send firewall and server logs in real time to external storage the attacker cannot delete.
- Document in advance the meaning of cumulative vs. interval values in firewall logs. This time the leak volume was misreported by a factor of 40.

**Management**
- Maintain the structure that let backups survive (separate storage), and run recovery drills at the 600-server scale regularly.
- When affiliate IT is jointly operated, a breach at one leads to a group-wide outage. Set per-affiliate isolation criteria and owners.
- Keep the calculation basis with any leak volume report, so over- or under-reporting can be corrected.

## 7. Sources

- Boannews, Kyowon Group hit by suspected ransomware cyberattack, services disrupted (2026.1.12): http://www.boannews.com/news/articleView.html?idxno=141438
- Boannews, Kyowon Group: 600 servers and 9.6 million people within scope of hacking incident (2026.1.14): http://www.boannews.com/news/articleView.html?idxno=141505
- Asia Economy (republished on Daum), Kyowon Group with affiliates breached one after another… hacker threats too (2026.1.12, could not be opened): https://v.daum.net/v/20260112110322438
- Byline Network, Kyowon Group traffic analysis shows signs of leak (2026.1.13): https://byline.network/2026/01/13-587/
- Money Today, Gumon (구몬) Kyowon hacked data is 3% of the first report (2026.2.8): https://www.mt.co.kr/policy/2026/02/08/2026020516314178968
- Report: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
