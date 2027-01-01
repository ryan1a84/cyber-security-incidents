# [Incident Record] Directorate State Protection and Intelligence (DSN, Austria)

> Summary: Part of the unclassified network accessed, classified network safe. Automated attack on a Microsoft web server flaw (likely NemesIIS).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-AUSTRIA-DSN |
| Target | Directorate State Protection and Intelligence (DSN, Austria) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.16 |
| Type | Unauthorized access |
| Damage | Part of the unclassified network accessed, classified network safe |
| Cause | Automated attack on a Microsoft web server flaw (likely NemesIIS) |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Austria's intelligence service DSN disclosed on Dec 16 that part of its network was hit in the worldwide wave of attacks on Microsoft web servers that began in early December. [Official]
- The attack was detected and stopped, and it is checking which data on unclassified systems were affected. Air-gapped classified networks were not. [Official]

## 2. Attack Techniques

- It says AI-supported tools automatically found vulnerable Microsoft web servers and attacked them at high speed. [Official] ([DSN, information on AI-generated bot attacks on Microsoft technology (2026.12)](https://www.dsn.gv.at/news50cc.html?id=6a53575a534b494d372f553d))
- Timing and technology point to NemesIIS (CVE-2026-142748), the .NET Framework flaw published on Dec 8, though the notice gives no number. [Inferred] ([DSN, information on AI-generated bot attacks on Microsoft technology (2026.12)](https://www.dsn.gv.at/news50cc.html?id=6a53575a534b494d372f553d))
- Where we looked: DSN notice.

## 3. Prevention Checkpoints

- **Patch exposed systems:** Patch known flaws on internet-facing servers within days, or block access if you cannot.
- **Shrink exposed web servers:** List all internet-facing IIS servers, keep only the necessary ones and put access control in front.
- **Segment operations:** Separate payment, logistics and production systems from office IT so core services keep running when office systems are shut down.

## References

- DSN, information on AI-generated bot attacks on Microsoft technology (2026.12.16): https://www.dsn.gv.at/news50cc.html?id=6a53575a534b494d372f553d

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
