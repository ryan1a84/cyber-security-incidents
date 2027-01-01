# [Incident Record] Caselle (municipal billing and accounting software, nine states, USA)

> Summary: Payments disrupted at 18 municipalities and utility districts in 9 states; some customer account and billing records accessed. Unauthorized access to hosted services; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-CASELLE |
| Target | Caselle (municipal billing and accounting software, nine states, USA) |
| Category | Overseas |
| Occurred | 12.25 |
| Disclosed | 12.28 |
| Type | Service outage |
| Damage | Payments disrupted at 18 municipalities and utility districts in 9 states; some customer account and billing records accessed |
| Cause | Unauthorized access to hosted services; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.25: Caselle blocked unauthorized activity and took online services down. [Reported]
- Norwalk and Clive in Iowa and Woodstock in Illinois reported access to utility customer records. [Reported]
- Names, addresses, account numbers and billing history are involved. It found no evidence that full card or bank numbers were accessed. [Reported]
- For some cities the link is inferred from timing and vendor. [Inferred]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([DysruptionHub, Caselle cyber incident profile (2026.12.30)](https://dysruptionhub.com/incidents/profiles/caselle-inc-2026-01/))
- Where we looked: DysruptionHub, HOL. No company notice was found.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Municipalities should ask the vendor for access logs on their own customer records.
- **Payment outage:** Decide in advance to pause late fees and shutoffs during an outage.

## References

- DysruptionHub, Caselle cyber incident profile (2026.12.30): https://dysruptionhub.com/incidents/profiles/caselle-inc-2026-01/
- DysruptionHub, Caselle cyberattack disrupts utility payments (2026.12.30): https://dysruptionhub.com/caselle-cyberattack-utility-payments/
- HOL, Caselle breach exposes utility account data (2026.12.31): https://hol.org/blog/caselle-utility-billing-breach

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
