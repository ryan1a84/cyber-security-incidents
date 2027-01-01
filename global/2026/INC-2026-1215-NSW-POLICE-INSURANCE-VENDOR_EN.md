# [Incident Record] NSW Police Force (third-party service linked from website, Australia)

> Summary: Insurance-related details possibly affected; count undisclosed. Third-party system reachable from the police website accessed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-NSW-POLICE-INSURANCE-VENDOR |
| Target | NSW Police Force (third-party service linked from website, Australia) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.15 |
| Type | Unauthorized access |
| Damage | Insurance-related details possibly affected; count undisclosed |
| Cause | Third-party system reachable from the police website accessed |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Access to a third-party provider's system reachable through the police website was reported on Dec 15. [Reported]
- Early investigation suggests insurance-related details may be affected. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([The Nightly, Listed: every Aussie company targeted by hacks (2026.12)](https://thenightly.com.au/australia/listed-every-aussie-company-targeted-by-hacks-c-23282109))
- Where we looked: The Nightly.

## 3. Prevention Checkpoints

- **Cause undisclosed:** List every outside service linked to the police website and obtain a check result for each.
- **Label outside services:** Show who runs linked screens and cut the fields they collect.

## References

- The Nightly, Listed: every Aussie company targeted by hacks (2026.12): https://thenightly.com.au/australia/listed-every-aussie-company-targeted-by-hacks-c-23282109

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
