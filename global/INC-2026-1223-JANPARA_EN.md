# [Incident Record] Janpara (used PC dealer, Japan)

> Summary: ~780,000 records: 690,000 members, buyback bank and ID numbers. Server accessed through web contractor's development environment.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-JANPARA |
| Target | Janpara (used PC dealer, Japan) |
| Category | Overseas |
| Occurred | 12.11 |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | ~780,000 records: 690,000 members, buyback bank and ID numbers |
| Cause | Server accessed through web contractor's development environment |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Its server was breached on December 11 and 780,673 records leaked, including 690,642 members. [Reported]
- It includes names, addresses, emails, hashed passwords and birth dates. Records of 3,304 mail-in buyback customers from 2002 to 2017 hold bank accounts, 2,250 of them with ID types and numbers. [Reported]
- The company reset all member passwords on December 15. [Reported]

## 2. Attack Techniques

- The attacker entered Janpara's server through the development environment of the contractor that built its website. [Reported] ([Techno Edge, 780,673 personal records leaked at Janpara (Japanese) (2026.12)](https://www.techno-edge.net/article/2026/12/24/6145.html))
- Where we looked: Techno Edge, NHK.

## 3. Prevention Checkpoints

- **Contractor access:** Cut links from contractor development environments to production and open them only on approval.
- **Old buyback records:** Delete bank and ID numbers of buyback customers once the legal retention period ends.

## References

- Techno Edge, 780,673 personal records leaked at Janpara (Japanese) (2026.12.24): https://www.techno-edge.net/article/2026/12/24/6145.html
- NHK, Used PC dealer Janpara leaks about 780,000 records (2026.12.24): https://news.web.nhk/newsweb/na/nd-20261224de96857

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
