# [Incident Record] Minkabu The Infonoid (stock site MINKABU and asset planner, Japan)

> Summary: 152,924 member records incl. emails; about 19,000 linked account and amount records. Flaw in third-party software exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-MINKABU-MEDIA |
| Target | Minkabu The Infonoid (stock site MINKABU and asset planner, Japan) |
| Category | Overseas |
| Occurred | 11.25 |
| Disclosed | 11.27 |
| Type | Data leak |
| Damage | 152,924 member records incl. emails; about 19,000 linked account and amount records |
| Cause | Flaw in third-party software exploited |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 11.25: Unauthorized use of MINKABU was found. On 11.26 related asset planner functions were stopped. [Official]
- 11.27: The company disclosed it. It does not hold logins for financial institutions. [Official]
- The second report on 12.4 put the count at 152,924 members. [Reported]

## 2. Attack Techniques

- A flaw in third-party software was exploited. The product name is undisclosed. [Reported] ([PRSOL:CC, Minkabu leaks 280,000 (2026.12.28, covers the first case)](https://www.prsol.cc/2026/12/28/minkabu-solution-breach-280k-credentials-analysis/))
- Where we looked: Minkabu filing, PRSOL:CC.

## 3. Prevention Checkpoints

- **Third-party software:** Track products and versions and assign emergency patching. (based on the inferred path)
- **Asset linking:** Keep account amounts encrypted in a DB separate from member data.

## References

- Minkabu, Filing on media service unauthorized access (2026.11.27): https://www2.jpx.co.jp/disc/44360/140120261127587952.pdf
- PRSOL:CC, Minkabu leaks 280,000 (2026.12.28, covers the first case): https://www.prsol.cc/2026/12/28/minkabu-solution-breach-280k-credentials-analysis/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
