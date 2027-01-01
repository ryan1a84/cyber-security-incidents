# [Incident Record] Queensland Department of Justice (work documents, Australia)

> Summary: About 11,300 documents accessed, including 12 sensitive matters on crime victims or witnesses. Staff shared a screen and login details on a Teams call from a fake IT worker.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1212-QLD-JUSTICE |
| Target | Queensland Department of Justice (work documents, Australia) |
| Category | Overseas |
| Occurred | 12.9 |
| Disclosed | 12.12 |
| Type | Voice phishing |
| Damage | About 11,300 documents accessed, including 12 sensitive matters on crime victims or witnesses |
| Cause | Staff shared a screen and login details on a Teams call from a fake IT worker |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.9: Seven staff got Teams calls from a fake IT worker. Downloads began soon after one was deceived. [Reported]
- Documents came from liquor and gaming regulation, courts, the public guardian and others. [Official]
- About 800 Legal Aid documents are included. [Reported]

## 2. Attack Techniques

- The attacker used a Teams call to get a screen share and login details. [Reported] ([ABC News, Victims' and witnesses' confidential information accessed (2026.12.12)](https://www.abc.net.au/news/2026-12-12/victims-witnesses-information-accessed-justice-dept-scam/107492478))
- The department described it as a scam and human error, not a system flaw. [Reported] ([ABC News, Victims' and witnesses' confidential information accessed (2026.12.12)](https://www.abc.net.au/news/2026-12-12/victims-witnesses-information-accessed-justice-dept-scam/107492478))
- Where we looked: Queensland Government updates, ABC News.

## 3. Prevention Checkpoints

- **External Teams calls:** Block calls and chats from outside tenants by default and allow only what is needed.
- **Help desk:** Tell staff IT never calls to ask for logins, and call back on an internal number.

## References

- Queensland Government, cyber response updates (2026.12.29): https://www.cdsb.qld.gov.au/news/cyber-response
- ABC News, Victims' and witnesses' confidential information accessed (2026.12.12): https://www.abc.net.au/news/2026-12-12/victims-witnesses-information-accessed-justice-dept-scam/107492478

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
