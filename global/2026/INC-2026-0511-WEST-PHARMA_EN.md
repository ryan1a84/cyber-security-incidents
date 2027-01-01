# [Incident Record] West Pharmaceutical Services (pharmaceutical packaging, USA)

> Summary: Data leaked and encrypted by ransomware, global production and shipments disrupted. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0511-WEST-PHARMA |
| Target | West Pharmaceutical Services (pharmaceutical packaging, USA) |
| Category | Overseas |
| Occurred | 5.4 |
| Disclosed | 5.11 |
| Type | Ransomware |
| Damage | Data leaked and systems encrypted, global production and shipments disrupted |
| Cause | Intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Injectable packaging company West Pharmaceutical disclosed ransomware damage in an SEC 8-K on May 11 [Official]. As it took down systems worldwide, production and receiving/shipping at multiple plants stopped [Official].

## 2. Attack Techniques

- The intrusion was first detected on May 4 and incident response began; on May 7 it was judged a material incident. [Official] ([StockTitan, West Pharmaceutical Services 8-K (2026.05.11)](https://www.stocktitan.net/sec-filings/WST/8-k-west-pharmaceutical-services-inc-reports-material-event-121ed3e9725b.html))
- Some data was exfiltrated and some systems were encrypted. [Official] ([StockTitan, West Pharmaceutical Services 8-K (2026.05.11)](https://www.stocktitan.net/sec-filings/WST/8-k-west-pharmaceutical-services-inc-reports-material-event-121ed3e9725b.html))
- To contain it, systems worldwide were proactively taken down; core business systems were restored, but production and shipping at some sites were still being restored. [Official] ([StockTitan, West Pharmaceutical Services 8-K (2026.05.11)](https://www.stocktitan.net/sec-filings/WST/8-k-west-pharmaceutical-services-inc-reports-material-event-121ed3e9725b.html))
- Palo Alto Unit 42 was brought in as the response firm, and the company's name did not appear on a leak site. [Reported] ([Industrial Cyber, Ransomware attacks on West Pharmaceutical and Foxconn (2026.05.14)](https://industrialcyber.co/manufacturing/ransomware-attacks-on-west-pharmaceutical-and-foxconn-highlight-growing-cyber-risks-to-manufacturing-sector/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: SEC 8-K (StockTitan copy), Industrial Cyber.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external access appliances (VPN, remote access) and admin accounts.
- **Production network separation:** Separate networks and accounts so that production and shipping systems can run independently when the business network is breached.

## References

- StockTitan, West Pharmaceutical Services 8-K (2026.05.11): https://www.stocktitan.net/sec-filings/WST/8-k-west-pharmaceutical-services-inc-reports-material-event-121ed3e9725b.html
- Industrial Cyber, Ransomware attacks on West Pharmaceutical and Foxconn (2026.05.14): https://industrialcyber.co/manufacturing/ransomware-attacks-on-west-pharmaceutical-and-foxconn-highlight-growing-cyber-risks-to-manufacturing-sector/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
