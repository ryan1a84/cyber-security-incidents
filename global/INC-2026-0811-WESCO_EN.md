# [Incident Record] Wesco (industrial distribution, USA)

> Summary: ExfilSquad claims theft of 2.6 million CRM records. Wesco acknowledged the incident but denied risk to sensitive data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0811-WESCO |
| Target | Wesco (industrial distribution, USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 8.11 |
| Type | Data leak |
| Damage | Claimed leak of 2.6 million CRM records; company says risk to sensitive data is low |
| Cause | Theft of cloud CRM data, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Electrical and communications products distributor Wesco said it is aware of a third party's claim to have exfiltrated CRM data and responded together with its cloud CRM provider [Official].
- It said it detected the activity quickly, found no ransomware or malware on its IT systems, and saw no risk to sensitive data such as cards and financial accounts [Official].

## 2. Attack Techniques

- ExfilSquad claimed to have taken about 2.6 million records, including customer and employee personal data, CRM user profiles, credit and business identification information, and authentication metadata, and published them after the negotiation deadline passed. [Claimed] ([BleepingComputer, Wesco confirms security incident after ExfilSquad claims (2026.8)](https://www.bleepingcomputer.com/news/security/wesco-confirms-security-incident-after-exfilsquad-claims-data-theft/))
- Security firms have analyzed that ExfilSquad targets loosely configured Microsoft Power Pages data tables, but a link to the Wesco incident has not been confirmed. [Reported] ([BleepingComputer, Wesco confirms security incident after ExfilSquad claims (2026.8)](https://www.bleepingcomputer.com/news/security/wesco-confirms-security-incident-after-exfilsquad-claims-data-theft/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer (quoting the company's statement), Privacy Guides roundup for the second week of August.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check guest (unauthenticated) access permissions and publicly exposed tables in cloud CRM and customer portals.
- **Catch it earlier:** Log bulk queries/exports via CRM APIs and receive alerts on them.

## References

- BleepingComputer, Wesco confirms security incident after ExfilSquad claims data theft (2026.8.11): https://www.bleepingcomputer.com/news/security/wesco-confirms-security-incident-after-exfilsquad-claims-data-theft/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
