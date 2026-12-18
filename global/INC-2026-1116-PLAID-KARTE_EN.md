# [Incident Record] PLAID KARTE (marketing SaaS, Japan)

> Summary: Linked data of 570 client companies and integration credentials of 754. Vulnerability in internal processing on a public path → credential theft → admin console access; data of cancelled customers not deleted.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-PLAID-KARTE |
| Target | PLAID KARTE (marketing SaaS, Japan) |
| Category | Overseas |
| Occurred | 11.13 |
| Disclosed | 11.16 |
| Type | Supply chain |
| Damage | Linked data of 570 client companies and integration credentials of 754 |
| Cause | Vulnerability in internal processing on a public path → credential theft → admin console access; data of cancelled customers not deleted |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- PLAID, which operates the marketing SaaS KARTE, issued an apology on November 16. The breach occurred early on November 13 and was detected at 8:59 the same day [Official].
- Part of the KARTE-linked data of 570 client companies and part of the external service integration credentials of 754 companies were taken [Official].
- Data of client companies that had already cancelled also remained beyond the scope of the terms of service and leaked as well [Official].

## 2. Attack Techniques

- From early November 13, the attacker tried multiple paths in turn. [Official] ([ScanNetSecurity, Account takeover using stolen credentials too: "KARTE" unauthorized access investigation results (2026.11.26)](https://scan.netsecurity.ne.jp/article/2026/11/26/56908.html))
- It exploited a vulnerability in an internal processing function on an externally public path. The vulnerability type was not disclosed. [Official] ([ScanNetSecurity, Account takeover using stolen credentials too: "KARTE" unauthorized access investigation results (2026.11.26)](https://scan.netsecurity.ne.jp/article/2026/11/26/56908.html))
- It then stole system and DB access credentials and extracted data from the DB. [Official] ([ScanNetSecurity, Account takeover using stolen credentials too: "KARTE" unauthorized access investigation results (2026.11.26)](https://scan.netsecurity.ne.jp/article/2026/11/26/56908.html))
- Using the stolen credentials, it took over client company accounts and also got into the admin console. [Official] ([ScanNetSecurity, Account takeover using stolen credentials too: "KARTE" unauthorized access investigation results (2026.11.26)](https://scan.netsecurity.ne.jp/article/2026/11/26/56908.html))
- Cancelled customers' data remained because of manually handled tasks and inadequate management. [Official] ([TechnoEdge (テクノエッジ), KARTE unauthorized access: PLAID admits leak of "post-cancellation data" (2026.11.20)](https://www.techno-edge.net/article/2026/11/20/5781.html))

## 3. Prevention Checkpoints

- **Internal functions on public paths:** Prevent internal processing functions from being exposed on externally reachable paths.
- **Credential storage:** Move DB and integration credentials to a secrets management tool, and make it possible to rotate client integration keys immediately in a leak.
- **Cancelled customer data:** Automate deletion of data of customers whose contracts ended, and audit whether it was deleted.

## References

- TechnoEdge (テクノエッジ), KARTE unauthorized access: PLAID admits leak of "post-cancellation data" (2026.11.20): https://www.techno-edge.net/article/2026/11/20/5781.html
- ScanNetSecurity, Account takeover using stolen credentials too: "KARTE" unauthorized access investigation results (2026.11.26): https://scan.netsecurity.ne.jp/article/2026/11/26/56908.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
