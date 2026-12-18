# [Incident Record] Ricardo (SMG online marketplace, Switzerland)

> Summary: Information of about 890,000 accounts exposed at Swiss second-hand trading platform Ricardo. Access through a vulnerability; type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1009-RICARDO-SMG |
| Target | Ricardo (SMG online marketplace, Switzerland) |
| Category | Overseas |
| Occurred | 10.7 |
| Disclosed | 10.9 |
| Type | Data leak |
| Damage | Names, addresses and phone numbers of about 890,000 accounts exposed |
| Cause | Unauthorized access by exploiting a vulnerability; vulnerability type undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Ricardo, operated by SMG Swiss Marketplace Group, stated that it detected suspicious activity on its servers on October 7 [Official].
- Names, postal addresses and phone numbers (company names for corporate members) of about 890,000 accounts were exposed; email addresses and passwords were not affected [Official].
- It reported to the Federal Data Protection and Information Commissioner (FDPIC) and announced a police complaint and a report to the National Cyber Security Centre (NCSC) [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company said it fully fixed the vulnerability that enabled the unauthorized access, but did not disclose the vulnerability type or exploitation method. [Official] ([SMG Swiss Marketplace Group (EQS News), Ricardo fixes security vulnerability affecting user data (2026.10.9)](https://live.deutsche-boerse.com/news/Ricardo-fixes-security-vulnerability-affecting-user-data-e3fdb090-bd04-439a-86b1-d06c30700c5a))
- Where we looked: SMG press release (distributed by EQS News).

## 3. Prevention Checkpoints

- **Vulnerability:** Check the authorization checks and patch status of web/API functions that return member information. (based on inferred path)
- **Bulk queries:** Set query volume limits that block consecutive member profile lookups from one source.

## References

- SMG Swiss Marketplace Group (EQS News), Ricardo fixes security vulnerability affecting user data (2026.10.9): https://live.deutsche-boerse.com/news/Ricardo-fixes-security-vulnerability-affecting-user-data-e3fdb090-bd04-439a-86b1-d06c30700c5a

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
