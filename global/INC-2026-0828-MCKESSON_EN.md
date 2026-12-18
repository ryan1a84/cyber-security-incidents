# [Incident Record] McKesson (pharmaceutical distribution and healthcare IT, USA)

> Summary: Data exfiltration from an external SaaS confirmed; scope under investigation. Unauthorized access to an external application (voice phishing claimed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0828-MCKESSON |
| Target | McKesson (pharmaceutical distribution and healthcare IT, USA) |
| Category | Overseas |
| Occurred | 8.21–8.25 |
| Disclosed | 8.28 |
| Type | Data leak |
| Damage | Data exfiltration from an external SaaS confirmed; scope under investigation |
| Cause | Unauthorized access to an external application (voice phishing claimed) |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- McKesson disclosed in an 8-K unauthorized access to an external (third-party) application and data exfiltration [Official]. ShinyHunters claims to have stolen 284 million patient-related rows, but this is unverified [Claimed]. Since the scale is undisclosed, Impact Scale is set to 'Small'.

## 2. Attack Techniques

- McKesson discovered the incident on August 25, confirmed unauthorized access to a third-party application and data exfiltration, and said the scope is under investigation. [Official] ([BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08)](https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/))
- ShinyHunters claims it tricked several employees with voice phishing to obtain Okta SSO accounts, then entered Salesforce and Snowflake and stole about 1TB from August 21 to 25. [Claimed] ([BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08)](https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/))
- There is a tip that the look-alike domain 'mckesson[.]claims' was used, which matches the ShinyHunters campaign documented by ReliaQuest. [Reported] ([BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08)](https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/))
- The group claims to have demanded 55.23 million USD. [Claimed] ([BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08)](https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/))

## 3. Prevention Checkpoints

- **SSO accounts:** Put phishing-resistant MFA and helpdesk identity verification procedures in place to block MFA approval and re-enrollment through phone impersonation. (based on inferred path)
- **SaaS exfiltration detection:** Tie bulk queries and exports from Salesforce and Snowflake, and new OAuth app connections, into real-time alerts.
- **Look-alike domains:** Monitor registrations of domains resembling the company name to block phishing pages quickly.

## References

- BleepingComputer, McKesson discloses breach after ShinyHunters claims patient data theft (2026.08.28): https://www.bleepingcomputer.com/news/security/mckesson-discloses-breach-after-shinyhunters-claims-patient-data-theft/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
