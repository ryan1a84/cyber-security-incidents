# [Incident Record] Xchanging Italy (shared IT provider for financial firms, DXC unit, Italy)

> Summary: Clients of about 30 financial firms: names, tax IDs, addresses, ID document data; count undisclosed. Files copied from a regulatory document exchange system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-XCHANGING-ITALY |
| Target | Xchanging Italy (shared IT provider for financial firms, DXC unit, Italy) |
| Category | Overseas |
| Occurred | 9.30 |
| Disclosed | 12.21 |
| Type | Supply chain (vendor) |
| Damage | Clients of about 30 financial firms: names, tax IDs, addresses, ID document data; count undisclosed |
| Cause | Files copied from a regulatory document exchange system |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 9.30–10.02: Files were copied from the document exchange system. [Reported]
- 12.21: Saxo SIM notified current and former clients. Accounts and logins were not affected. [Reported]
- 12.30, Reuters: Deutsche Bank's Italian unit and Eurizon were also hit. Eurizon lost fund holding data. Talks with the regulator delayed notices by almost three months. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. DXC and Deutsche Bank did not comment. [Reported] ([Reuters via KELO, Cyberattack on IT provider affects dozens of Italian financial firms (2026.12.30)](https://kelo.com/2026/12/30/exclusive-cyberattack-on-it-provider-affects-dozens-of-italian-financial-firms-sources-say/))
- Where we looked: Reuters, DailySecu.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Delete regulatory files from the exchange system once they are submitted.
- **Former clients:** Check whether vendors still hold ID data of former clients.

## References

- Reuters via KELO, Cyberattack on IT provider affects dozens of Italian financial firms (2026.12.30): https://kelo.com/2026/12/30/exclusive-cyberattack-on-it-provider-affects-dozens-of-italian-financial-firms-sources-say/
- DailySecu, IT vendor for Italian financial firms hacked (2026.12.31): https://www.dailysecu.com/news/articleView.html?idxno=210621

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
