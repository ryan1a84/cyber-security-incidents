# [Incident Record] Singapore Pools (state-owned lottery and betting, customer onboarding module, Singapore)

> Summary: About 494,000 people: names, ID numbers, addresses, birth dates; about 500 supporting documents. Unauthorized access to the onboarding module; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-SINGAPORE-POOLS |
| Target | Singapore Pools (state-owned lottery and betting, customer onboarding module, Singapore) |
| Category | Overseas |
| Occurred | detected 12.26 |
| Disclosed | 12.29 |
| Type | Data leak |
| Damage | About 494,000 people: names, ID numbers, addresses, birth dates; about 500 supporting documents |
| Cause | Unauthorized access to the onboarding module; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.26: The breach of the identity check module was found and contained at 23:45 that day. [Reported]
- 12.29: It was announced. Customers verified at branches or by video are affected; Singpass users are not. [Reported]
- It found no evidence that betting systems or balances were touched. [Reported]

## 2. Attack Techniques

- The breached system was built by an outside vendor. The entry method is undisclosed. [Reported] ([Forethreat, Singapore Pools incident (2026.12.31)](https://forethreat.com/news/singapore-pools-customer-onboarding-module-breach-dec-2026/))
- Where we looked: MustShareNews, Forethreat.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check that ID data is removed from the onboarding system once verification ends.
- **Vendor-built systems:** Include vendor-built modules in vulnerability checks and log collection.

## References

- MustShareNews, Singapore Pools data breach (2026.12.30): https://mustsharenews.com/singapore-pools-data-breach/
- Forethreat, Singapore Pools incident (2026.12.31): https://forethreat.com/news/singapore-pools-customer-onboarding-module-breach-dec-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
