# [Incident Record] Hong Kong Adventist Hospital (Stubbs Road and Tsuen Wan, Hong Kong)

> Summary: About 1.61 million people: names, ID numbers, clinical records and imaging reports accessed. Patient record systems accessed after odd activity on the web portal.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-HK-ADVENTIST-HOSPITAL |
| Target | Hong Kong Adventist Hospital (Stubbs Road and Tsuen Wan, Hong Kong) |
| Category | Overseas |
| Occurred | 11.18 (detected) |
| Disclosed | 12.1 |
| Type | Data leak |
| Damage | About 1.61 million people: names, ID numbers, clinical records and imaging reports accessed |
| Cause | Patient record systems accessed after odd activity on the web portal |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 11.18 or so: Unusual activity was seen on the Stubbs Road web portal. [Reported]
- 12.1: The hospital said 1,244 people were affected and clinical records were not. [Reported]
- 12.31: The figure rose to 1.61 million: about 646,000 at Stubbs Road and 965,000 at Tsuen Wan. Overlap is not stated. [Reported]
- The link to the government eHealth system was suspended. [Reported]

## 2. Attack Techniques

- How the intruder moved from the portal to the record systems is undisclosed. [Reported] ([HOL, Hong Kong Adventist Hospital breach expansion (2026.12.31)](https://hol.org/blog/hong-kong-adventist-hospital-breach-expansion))
- Where we looked: The Standard, HOL.

## 3. Prevention Checkpoints

- **Patient portal:** Cut the direct route from portal to record systems and relay only needed lookups. (based on inferred path)
- **First probe:** Check logs at linked hospitals and departments before the first announcement.

## References

- The Standard, HK Adventist Hospital data breach expands to 1.61m (2026.12.31): https://www.thestandard.com.hk/news/article/352816/HK-Adventist-Hospital-data-breach-expands-to-161m-across-two-branches
- HOL, Hong Kong Adventist Hospital breach expansion (2026.12.31): https://hol.org/blog/hong-kong-adventist-hospital-breach-expansion

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
