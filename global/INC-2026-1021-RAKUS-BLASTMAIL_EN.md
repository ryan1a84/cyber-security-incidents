# [Incident Record] RAKUS Light Cloud (BlastMail email delivery; Toyama, Tokyo and others, Japan)

> Summary: Contacts of all clients and recipient lists of 344 contracts, incl. about 26,000 in Okazaki. Two API servers breached, then databases accessed; path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1021-RAKUS-BLASTMAIL |
| Target | RAKUS Light Cloud (BlastMail email delivery; Toyama, Tokyo and others, Japan) |
| Category | Overseas |
| Occurred | 10.21 (detected) |
| Disclosed | 10.21 |
| Type | Supply chain |
| Damage | Contacts of all clients and recipient lists of 344 contracts, incl. about 26,000 in Okazaki |
| Cause | Two API servers breached, then databases accessed; path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 10.21 00:30: Suspicious access was found, the service stopped, and the leak confirmed the same day. [Reported]
- Company names, contacts, phones, emails and contract details of all clients leaked. Some recipient lists leaked too. [Official]
- Possible leaks: about 7,000 records at Toyama job sites, up to about 16,000 people in Tokyo, about 4,300 in Nagano and 2,045 in Fukuoka. [Reported]

## 2. Attack Techniques

- Outsiders ran commands on two API servers, then reached the sales system and service databases and took data. [Official] ([Rakus, second report on BlastMail unauthorized access (2026.10.21)](https://www.rakus.co.jp/news/2026/1021-3.html))
- The first entry path is under investigation. [Official] ([Rakus, second report on BlastMail unauthorized access (2026.10.21)](https://www.rakus.co.jp/news/2026/1021-3.html))
- Where we looked: Rakus second report, KNB, Security Karte. CNET and Security Lab were seen as search result titles only.

## 3. Prevention Checkpoints

- **API servers:** Avoid accounts that can read the whole service DB; split by client.
- **Recipient lists:** Upload lists only when sending and delete them afterwards.

## References

- Rakus, second report on BlastMail unauthorized access (2026.10.21): https://www.rakus.co.jp/news/2026/1021-3.html
- KNB, about 7,000 records possibly leaked from Toyama company information sites (2026.10.22): https://www.wacoca.com/news/2963394/
- Security Karte, BlastMail summary (2026.12): https://security-karte.jp/incidents/rakus-blastmail-2026/
- CNET Japan, leaks of recipient lists confirmed in 344 BlastMail contracts (2026): https://news.yahoo.co.jp/articles/7d0d2631d5915fed6ca9d66cb4eab73415546315
- Security Lab, about 26,000 Okazaki safety mail addresses (2026.10.23): https://rocket-boys.co.jp/security-measures-lab/okazaki_blastmail_26000_email_potential_leak_20261023/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
