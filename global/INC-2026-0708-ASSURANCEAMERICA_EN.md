# [Incident Record] AssuranceAmerica (US)

> Summary: Driver's license numbers and insurance information of 6.99 million people. Employee account taken over, then files copied.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0708-ASSURANCEAMERICA |
| Target | AssuranceAmerica (US) |
| Category | Overseas |
| Occurred | 3.17 |
| Disclosed | 7.8 |
| Type | Data leak |
| Damage | Driver's license numbers and insurance information of 6.99 million people leaked |
| Cause | Account taken over in an attack targeting an employee, then system intrusion |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US auto insurer AssuranceAmerica reported to state attorneys general that driver's license numbers, insurance policy and claims handling information of 6.99 million customers had been taken [Official].
- It discovered the intrusion on March 17, finished the investigation on June 15, and began notifying on July 10. It took nearly four months from discovery to notification.
- An attack targeting one employee was the starting point, and the company only said it blocked the compromised account.

## 2. Attack Techniques

- The attacker targeted one employee, and the company said it deactivated the compromised credentials. [Official] ([TechCrunch, Another massive data breach exposed millions of drivers' license numbers (2026.07)](https://techcrunch.com/2026/07/08/another-massive-data-breach-exposed-millions-of-drivers-license-numbers/))
- How the credentials were obtained (phishing, malware, etc.) was not disclosed. [Reported] ([TechCrunch, Another massive data breach exposed millions of drivers' license numbers (2026.07)](https://techcrunch.com/2026/07/08/another-massive-data-breach-exposed-millions-of-drivers-license-numbers/))
- The leaked items are names, contacts, driver's license numbers, insurance policies, vehicles and claims handling information. Based on filings with the Indiana and Maine attorneys general, 6.99 million people are affected. [Official] ([TechCrunch, Another massive data breach exposed millions of drivers' license numbers (2026.07)](https://techcrunch.com/2026/07/08/another-massive-data-breach-exposed-millions-of-drivers-license-numbers/))
- Check Point also summarized it as an incident in which the attacker got in with credentials stolen by targeting an employee. [Reported] ([Check Point Research, 13th July Threat Intelligence Report (2026.07)](https://research.checkpoint.com/2026/13th-july-threat-intelligence-report/))

## 3. Prevention Checkpoints

- **Employee accounts:** Switch business accounts used from outside to phishing-resistant MFA (FIDO2, etc.).
- **Bulk lookups:** Write detection rules for a single account copying or downloading customer files in bulk.
- **Stored data:** Keep identifiers such as driver's license numbers only to the extent needed for business, and encrypt them.

## References

- TechCrunch, AssuranceAmerica leaks driver's license numbers of 6.99 million people (2026.7.8): https://techcrunch.com/2026/07/08/another-massive-data-breach-exposed-millions-of-drivers-license-numbers/
- Check Point Research, 13th July Threat Intelligence Report (2026.7.13): https://research.checkpoint.com/2026/13th-july-threat-intelligence-report/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
