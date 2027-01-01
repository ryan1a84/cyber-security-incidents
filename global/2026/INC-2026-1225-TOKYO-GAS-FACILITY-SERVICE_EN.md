# [Incident Record] Tokyo Gas Facility Service (Tokyo Gas group, Japan)

> Summary: ~655,000 personal records possibly leaked. External cloud service it used was accessed, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-TOKYO-GAS-FACILITY-SERVICE |
| Target | Tokyo Gas Facility Service (Tokyo Gas group, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.25 |
| Type | Data leak |
| Damage | ~655,000 personal records possibly leaked |
| Cause | External cloud service it used was accessed, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Tokyo Gas Facility Service announced on December 25 that an external cloud service it used had been accessed and about 655,000 personal records may have leaked. [Reported]
- Two days earlier Tokyo Gas itself had announced a leak of about 45,000 records through an external IT service. Whether both involve the same provider is undisclosed. [Reported]

## 2. Attack Techniques

- The external cloud service was breached, not the company's own network. [Reported] ([NHK, Tokyo Gas group company, about 650,000 personal records may have leaked (2026.12)](https://news.web.nhk/newsweb/na/nd-20261225de97845))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([NHK, Tokyo Gas group company, about 650,000 personal records may have leaked (2026.12)](https://news.web.nhk/newsweb/na/nd-20261225de97845))
- Where we looked: NHK (only the opening is public).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Get the provider's findings and first establish whether the fault lay in your accounts or the provider.
- **Group-wide check:** Compile external services used across the group and check access control where customer data is held.

## References

- NHK, Tokyo Gas group company, about 650,000 personal records may have leaked (2026.12.25): https://news.web.nhk/newsweb/na/nd-20261225de97845

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
