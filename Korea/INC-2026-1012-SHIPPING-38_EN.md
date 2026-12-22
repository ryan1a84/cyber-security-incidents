# [Incident Record] 38 shipping and port companies

> Summary: Demand of about USD 1.2 billion. Inferred to be via a shipping software vendor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1012-SHIPPING-38 |
| Target | 38 shipping and port companies |
| Category | Domestic |
| Occurred | 10.12 |
| Disclosed | 10.12 |
| Type | Ransomware/extortion |
| Damage | Demand of about USD 1.2 billion |
| Cause | Inferred to be via a shipping software vendor |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Inferred] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Analysis that a single vendor's customer-support data store (archive) was breached is most likely [Reported/Inferred]
- 21 or more are customers of the same shipping software vendor.
- Many companies cannot be explained by infostealer infection records alone, which N0n mainly uses.
- The vendor has not confirmed a breach.

## 2. Detailed Analysis (3.5 Ransomware (Manufacturing, Shipping, Healthcare))

- **LG Energy Solution:** Preemptively cutting off the network to stop the spread halted global production for about 87 hours. Details are covered separately in 3.7.
- **Shipping and ports:** N0n posted 38 companies at once, and since 21 or more are customers of the same shipping software vendor, routing through a single vendor is widely suggested (unconfirmed). This group is known to often intrude using accounts stolen by infostealers.
- **136 medical institutions:** Client hospitals were infected in a chain through a single medical information system maintenance vendor. A case where the remote maintenance path became the attack path as-is.
- The Ministry of Science and ICT (MSIT) said a structure has taken hold in which ransomware-as-a-service (RaaS) and initial access brokers (IAB) divide labor, buying stolen accounts and remote access to attack.

## 3. Attack Techniques

- The suspected vendor is CyberLogitec (사이버로지텍), and 7 of 85 sample files contain its product names. [Inferred] ([Safeguard, n0n Maritime Extortion Claims: 38 Firms (2026.10.24)](https://safeguard.sh/resources/blog/n0n-maritime-extortion-38-companies-cyberlogitec))
- The products mentioned are OPUS Terminal, ALLEGRO, OPUS Bulk, CARA, OPUS D&D. [Claimed] ([Safeguard, n0n Maritime Extortion Claims: 38 Firms (2026.10.24)](https://safeguard.sh/resources/blog/n0n-maritime-extortion-38-companies-cyberlogitec))
- SOCRadar found many victims had no accounts matching infostealer logs. [Reported] ([SOCRadar, n0n Group Puts Dozens of Global Ports and Shipping on Its Leak Site (2026.10.13)](https://socradar.io/blog/n0n-group-global-ports-shipping-leak/))
- 60MB~2.4GB and 18~774 files per victim, consistent with the size of a single application repository. [Inferred] ([SOCRadar, n0n Group Puts Dozens of Global Ports and Shipping on Its Leak Site (2026.10.13)](https://socradar.io/blog/n0n-group-global-ports-shipping-leak/))
- N0n extorts after stealing data without encryption, and demands 10% as an entry fee to the negotiation room. [Claimed] ([SOCRadar, n0n Group Puts Dozens of Global Ports and Shipping on Its Leak Site (2026.10.13)](https://socradar.io/blog/n0n-group-global-ports-shipping-leak/))
- CyberLogitec confirmed only the client relationships, not whether it was breached. [Reported] ([Safeguard (citing Daily Log (데일리로그)), n0n Maritime Extortion Claims (2026.10.24)](https://safeguard.sh/resources/blog/n0n-maritime-extortion-38-companies-cyberlogitec))

## 4. Prevention Checkpoints

- **Vendor support data:** Inventory the data handed to shipping software vendors for customer support. (based on inferred path)
- **Leak postings:** Continuously monitor whether the company name appears on extortion groups' leak sites.

## References

- Cyprus Shipping News, n0n 38 shipping companies (2026.10.20): https://cyprusshippingnews.com/2026/10/20/non-cyber-extortion-incident-involving-38-maritime-companies-likely-traces-back-to-a-single-vendor/
- Safeguard, n0n Maritime Extortion Claims: 38 Firms (2026.10.24): https://safeguard.sh/resources/blog/n0n-maritime-extortion-38-companies-cyberlogitec
- SOCRadar, n0n Group Puts Dozens of Global Ports and Shipping on Its Leak Site (2026.10.13): https://socradar.io/blog/n0n-group-global-ports-shipping-leak/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
