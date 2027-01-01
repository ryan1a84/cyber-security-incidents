# [Incident Record] Opper (press subscription management, France)

> Summary: Subscribers of about 40 media outlets (count undisclosed). Unauthorized access to a subscription tool, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-OPPER-PRESS |
| Target | Opper (press subscription management, France) |
| Category | Overseas |
| Occurred | identified 12.17 |
| Disclosed | 12.21 |
| Type | Supply chain |
| Damage | Subscribers of about 40 media outlets (count undisclosed) |
| Cause | Unauthorized access to a subscription tool, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Opper, which manages subscriptions for many French publishers, was breached and subscriber data of about 40 outlets, roughly 10% of its clients, were stolen. [Reported]
- The first activity was identified on Dec 17 and the firm issued a statement on Dec 22. Data types and volume vary by outlet. [Reported]
- Opper filed a complaint and the CNIL confirmed receiving a notification. [Reported]

## 2. Attack Techniques

- The shared subscription management tool was accessed, not the outlets' own sites. [Reported] ([Europe 1 (AFP), report on subscriber data of about 40 French media stolen via a vendor (2026.12)](https://www.europe1.fr/node/1263314))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Europe 1 (AFP), report on subscriber data of about 40 French media stolen via a vendor (2026.12)](https://www.europe1.fr/node/1263314))
- Where we looked: Europe 1 (AFP).

## 3. Prevention Checkpoints

- **Isolate tenants:** Split keys and storage per tenant so one breached customer or shared tool does not open the rest.
- **Minimize vendor data:** Send vendors only the customer fields the job needs, and get proof of deletion once it is done.
- **Purge ex-subscribers:** Sync deletions so addresses and payment data of ended subscriptions are removed at the vendor too.

## References

- Europe 1 (AFP), report on subscriber data of about 40 French media stolen via a vendor (2026.12.23): https://www.europe1.fr/node/1263314

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
