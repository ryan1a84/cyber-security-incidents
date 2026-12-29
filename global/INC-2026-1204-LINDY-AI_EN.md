# [Incident Record] Lindy (AI assistant service, US)

> Summary: Customer email addresses and stored email subjects or text; count undisclosed. System flaw believed exploited; company accounts at outside AI services misused.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-LINDY-AI |
| Target | Lindy (AI assistant service, US) |
| Category | Overseas |
| Occurred | 11.7 |
| Disclosed | 12.04 |
| Type | Data leak |
| Damage | Customer email addresses and stored email subjects or text; count undisclosed |
| Cause | System flaw believed exploited; company accounts at outside AI services misused |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 11.7: an attacker entered the systems and used Lindy-owned accounts to reach outside AI services. Records with customer data were also accessed. [Official]
- Customer notices are dated 12.4, and the filing with the California Attorney General followed on 12.14. [Official]

## 2. Attack Techniques

- The company said it fixed the flaw it believes was used. The type is undisclosed. [Official] ([California Attorney General, Lindy sample notice (2026.12.04)](https://oag.ca.gov/system/files/CA-AG-sample-notice-2026-12-04.pdf))
- The use of company accounts at AI services suggests the attacker also wanted free AI usage (LLMjacking). [Inferred] ([California Attorney General, Lindy sample notice (2026.12.04)](https://oag.ca.gov/system/files/CA-AG-sample-notice-2026-12-04.pdf))
- Where we looked: California Attorney General filing, OpenClassActions.

## 3. Prevention Checkpoints

- **AI service keys:** Set spending caps and source restrictions on outside AI keys and revoke them on a sudden spike.
- **Email content:** Delete email subjects and text once the assistant has finished the task.

## References

- California Attorney General, Lindy sample notice (2026.12.04): https://oag.ca.gov/system/files/CA-AG-sample-notice-2026-12-04.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
