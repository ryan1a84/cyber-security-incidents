# [Incident Record] Amplifin (debit order collector, South Africa)

> Summary: Entire client base incl. Curro: ID numbers, bank, debit data. Flaw in third-party software on web servers exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-AMPLIFIN |
| Target | Amplifin (debit order collector, South Africa) |
| Category | Overseas |
| Occurred | 12.6-12.10 |
| Disclosed | 12.17 |
| Type | Data leak |
| Damage | Entire client base incl. Curro: ID numbers, bank, debit data |
| Cause | Flaw in third-party software on web servers exploited |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Debit order collector Amplifin was breached on Dec 6-10, and its client, school group Curro, told parents on Dec 17. [Reported]
- The breach hit Amplifin's entire client base, not only Curro. Names, ID numbers, contacts, bank accounts, branch codes and debit records may have been copied. [Reported]
- Records go back several years and include cancelled debit orders. [Reported]

## 2. Attack Techniques

- The attacker exploited a vulnerability in third-party software on Amplifin's web servers. The product was not named. [Reported] ([ITWeb, Curro parents' banking details exposed in Amplifin cyber-attack (2026.12)](https://www.itweb.co.za/article/curro-parents-banking-details-exposed-in-amplifin-cyber-attack/xA9POvNEBYZqo4J8))
- The company removed the software and replaced system keys and passwords. [Reported] ([ITWeb, Curro parents' banking details exposed in Amplifin cyber-attack (2026.12)](https://www.itweb.co.za/article/curro-parents-banking-details-exposed-in-amplifin-cyber-attack/xA9POvNEBYZqo4J8))
- Where we looked: ITWeb.

## 3. Prevention Checkpoints

- **Trim third-party software:** Inventory third-party software on payment web servers and remove what is unused.
- **Erase cancelled mandates:** Delete bank data of cancelled debit orders after the legal period and isolate it before then.
- **Faster vendor notice:** Require 24-hour notice in contracts. Here the client was told four days after access ended.

## References

- ITWeb, Curro parents' banking details exposed in Amplifin cyber-attack (2026.12.18): https://www.itweb.co.za/article/curro-parents-banking-details-exposed-in-amplifin-cyber-attack/xA9POvNEBYZqo4J8

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
