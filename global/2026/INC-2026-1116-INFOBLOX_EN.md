# [Incident Record] Infoblox (network security, US)

> Summary: Some company information; customer sensitive data exfiltrated (reported). Via a breach of the outsourced SharePoint data migration vendor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-INFOBLOX |
| Target | Infoblox (network security, US) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.16 |
| Type | Data leak |
| Damage | Some company information; customer sensitive data exfiltrated (reported) |
| Cause | Via a breach of the outsourced SharePoint data migration vendor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Network and security company Infoblox confirmed that some company information was accessed without authorization via a breached third-party data migration vendor [Official].
- Sources said customer sensitive data was also taken; the number of affected customers was not disclosed [Reported].

## 2. Attack Techniques

- The company said the access occurred through a breached third-party data migration vendor. [Official] ([TechCrunch, Cyber giant Infoblox confirms security incident after hackers access 'company information' (2026.11)](https://techcrunch.com/2026/11/16/cyber-giant-infoblox-confirms-security-incident-after-hackers-access-company-information/))
- Two sources said the vendor handled SharePoint data migration. [Reported] ([TechCrunch, Cyber giant Infoblox confirms security incident after hackers access 'company information' (2026.11)](https://techcrunch.com/2026/11/16/cyber-giant-infoblox-confirms-security-incident-after-hackers-access-company-information/))
- It said products, cloud services, updates and build processes were not affected. [Official] ([TechCrunch, Cyber giant Infoblox confirms security incident after hackers access 'company information' (2026.11)](https://techcrunch.com/2026/11/16/cyber-giant-infoblox-confirms-security-incident-after-hackers-access-company-information/))

## 3. Prevention Checkpoints

- **Migration work permissions:** Open data migration vendor accounts only for the work period and scope, and revoke them immediately when done.
- **External account monitoring:** Raise alerts on bulk downloads by outsourced vendor accounts.

## References

- TechCrunch, Cyber giant Infoblox confirms security incident after hackers access 'company information' (2026.11.16): https://techcrunch.com/2026/11/16/cyber-giant-infoblox-confirms-security-incident-after-hackers-access-company-information/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
