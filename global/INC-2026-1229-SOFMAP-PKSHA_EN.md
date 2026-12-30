# [Incident Record] Sofmap (electronics retailer, via PKSHA FAQ inquiry system, Japan)

> Summary: 110,798 inquiry records: emails, names and point card numbers. Unauthorized login to vendor admin page; inquiry form function abused.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-SOFMAP-PKSHA |
| Target | Sofmap (electronics retailer, via PKSHA FAQ inquiry system, Japan) |
| Category | Overseas |
| Occurred | 11.6 |
| Disclosed | 12.29 |
| Type | Supply chain (outsourced processor) |
| Damage | 110,798 inquiry records: emails, names and point card numbers |
| Cause | Unauthorized login to vendor admin page; inquiry form function abused |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 11.6 to 11.7: A third party logged in to the PKSHA FAQ admin page and took data. [Official]
- 12.3 and 12.9: Separate access abused the inquiry form function. [Official]
- Inquiries from 2017.9.26 to 2026.11.6 are covered. Fourteen entries look like credit card numbers. [Official]

## 2. Attack Techniques

- The vendor PKSHA Technology's admin page was accessed with an unauthorized login. How the account was obtained is undisclosed. [Official] ([Sofmap, customer data leak via vendor system (2026.12.29)](https://www.sofmap.co.jp/news/2026/207))
- Where we looked: Sofmap notice. PKSHA's notice was not read.

## 3. Prevention Checkpoints

- **Inquiry systems:** Add MFA and IP limits to admin pages and delete old inquiries. Nine years remained here.
- **PKSHA FAQ users:** Check admin access logs since 11.6.

## References

- Sofmap, customer data leak via vendor system (2026.12.29): https://www.sofmap.co.jp/news/2026/207

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
