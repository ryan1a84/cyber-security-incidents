# [Incident Record] French Directorate General of Public Finances FICOBA (France)

> Summary: IBANs, account holder identities and addresses of 1.2 million accounts viewed. Theft of a civil servant account used for inter-ministerial information exchange.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0218-FICOBA |
| Target | French Directorate General of Public Finances FICOBA (France) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.18 |
| Type | Data leak |
| Damage | IBANs, account holder identities and addresses of 1.2 million accounts viewed |
| Cause | Theft of a civil servant account used for inter-ministerial information exchange |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Directorate General of Public Finances (DGFiP) announced on February 18 that there had been unauthorized access to FICOBA, France's national bank account registry, since late January [Official]. The account of a civil servant with inter-ministerial information exchange rights was stolen, and about 1.2 million accounts are affected [Official].

## 2. Attack Techniques

- From late January, the attacker logged in by stealing the credentials of a civil servant with access rights for inter-ministerial information exchange. [Official] ([French Directorate General of Public Finances (impots.gouv.fr), Illegitimate access to the national bank account file (FICOBA) (2026.2)](https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba))
- Exposed information was account information (RIB, IBAN), account holder identity and address; in a February 27 update it corrected that taxpayer numbers were not viewed. [Official] ([French Directorate General of Public Finances (impots.gouv.fr), Illegitimate access to the national bank account file (FICOBA) (2026.2)](https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba))
- It immediately restricted access, is investigating with ANSSI, and filed a report with CNIL and a criminal complaint. [Official] ([French Directorate General of Public Finances (impots.gouv.fr), Illegitimate access to the national bank account file (FICOBA) (2026.2)](https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba))
- Authorities stated that balances could not be viewed and transactions could not be made. [Reported] ([SOCRadar, Major Cyber Attacks of February 2026 (2026.3)](https://socradar.io/blog/major-cyber-attacks-february-2026/))

## 3. Prevention Checkpoints

- **Inter-agency accounts:** Apply MFA and access location restrictions to lookup accounts issued to other ministries.
- **Bulk query detection:** Compare each account's daily query volume and query patterns against a baseline and block abnormal queries immediately.
- **Damage reduction:** Narrow the query scope by business purpose so a single account cannot sweep the entire registry.

## References

- French Directorate General of Public Finances (impots.gouv.fr), Illegitimate access to the national bank account file (FICOBA) (2026.2): https://impots.gouv.fr/actualite/acces-illegitimes-au-fichier-national-des-comptes-bancaires-ficoba
- SOCRadar, Major Cyber Attacks of February 2026 (2026.3): https://socradar.io/blog/major-cyber-attacks-february-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
