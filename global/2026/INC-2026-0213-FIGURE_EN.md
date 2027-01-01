# [Incident Record] Figure Technology Solutions (US)

> Summary: Names, addresses and dates of birth of about 967,000 customers leaked. Account taken over through social engineering of an employee.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0213-FIGURE |
| Target | Figure Technology Solutions (US) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.13 |
| Type | Data leak |
| Damage | Names, addresses and dates of birth of about 967,000 customers leaked |
| Cause | Account taken over through social engineering of an employee |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Blockchain-based lending fintech Figure confirmed that files were leaked after an employee was tricked by a social engineering attack [Official]. ShinyHunters released 2.5GB after a ransom was refused, and researcher analysis identified about 967,000 unique email addresses [Reported].

## 2. Attack Techniques

- The company said an employee was tricked by a social engineering attack and 'a limited number of files' were stolen. [Official] ([TechCrunch, Fintech lending giant Figure confirms data breach (2026.2)](https://techcrunch.com/2026/02/13/fintech-lending-giant-figure-confirms-data-breach/))
- ShinyHunters claimed it also breached Figure in a campaign targeting Okta SSO customers, but the company did not confirm this. [Claimed] ([TechCrunch, Fintech lending giant Figure confirms data breach (2026.2)](https://techcrunch.com/2026/02/13/fintech-lending-giant-figure-confirms-data-breach/))
- The leaked data contained customer names, home addresses, dates of birth and phone numbers. [Reported] ([TechCrunch, Fintech lending giant Figure confirms data breach (2026.2)](https://techcrunch.com/2026/02/13/fintech-lending-giant-figure-confirms-data-breach/))
- 967,200 unique email addresses were identified in the released data. [Reported] ([SOCRadar, Major Cyber Attacks of February 2026 (2026.3)](https://socradar.io/blog/major-cyber-attacks-february-2026/))

## 3. Prevention Checkpoints

- **SSO accounts:** Strengthen identity verification for password and MFA resets via the helpdesk or phone, and use phishing-resistant FIDO2 authentication.
- **Abnormal downloads:** Detect in real time a single account downloading customer files in bulk.
- **Reducing damage:** Narrow access to customer ledger files by job function so that one account cannot take everything.

## References

- TechCrunch, Fintech lending giant Figure confirms data breach (2026.2): https://techcrunch.com/2026/02/13/fintech-lending-giant-figure-confirms-data-breach/
- SOCRadar, Major Cyber Attacks of February 2026 (2026.3): https://socradar.io/blog/major-cyber-attacks-february-2026/
- Privacy Guides, Data Breach Roundup (Feb 13 – Feb 19, 2026) (2026.2): https://www.privacyguides.org/posts/2026/02/20/data-breach-roundup-feb-6-feb-12-2026-2

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
