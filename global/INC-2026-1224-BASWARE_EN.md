# [Incident Record] Basware (e-invoicing and accounts payable, Finland)

> Summary: Clients' supplier data, invoices, accounts accessed; service disrupted. Unauthorized access to the e-invoicing platform, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-BASWARE |
| Target | Basware (e-invoicing and accounts payable, Finland) |
| Category | Overseas |
| Occurred | 12.15~18 |
| Disclosed | 12.24 |
| Type | Supply chain |
| Damage | Clients' supplier data, invoices, accounts accessed; service disrupted |
| Cause | Unauthorized access to the e-invoicing platform, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Outsiders accessed the platform of e-invoicing firm Basware. Reports differ on the date: Dec 15 (Belga) or Dec 18 (BornCity). [Reported]
- Supplier data, invoices and user accounts are involved. It has over 6,500 clients worldwide, including ENGIE, Carglass France and DHL. [Reported]
- Belgium's Europabank says records of about 20,000 past invoice recipients may have been accessed and has cut its connection. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([BornCity, Sicherheits-News Sammelbeitrag (2026.12)](https://borncity.com/blog/2026/12/24/sicherheits-news-sammelbeitrag-zum-24-12-2026/))
- Where we looked: BornCity, DH (Belga).

## 3. Prevention Checkpoints

- **Cut integrations fast:** Define an owner and a procedure to revoke and reissue API keys and linked accounts as soon as a partner is breached.
- **Verify invoice accounts:** After service resumes, check account numbers and amounts against known supplier data before paying.
- **Isolate tenants:** Split keys and storage per tenant so one breached customer or shared tool does not open the rest.

## References

- BornCity, Sicherheits-News Sammelbeitrag (2026.12.24): https://borncity.com/blog/2026/12/24/sicherheits-news-sammelbeitrag-zum-24-12-2026/
- DH (Belga), Un incident de sécurité chez le partenaire de facturation d'Europabank (2026.12.24): https://www.dhnet.be/dernieres-depeches/2026/12/24/cyberattaques-un-incident-de-securite-chez-le-partenaire-de-facturation-deuropabank-BF3LKLIPORERXKNKQWOH4KMJ5M/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
