# [Incident Record] manaable (training management system; MHLW, Aichi and 43 organizations, Japan)

> Summary: Members and trainees of 43 organizations possibly leaked; about 3,800 in Aichi, 1,662 for MHLW. A flaw in the internal processing of a non-public API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-MANAABLE |
| Target | manaable (training management system; MHLW, Aichi and 43 organizations, Japan) |
| Category | Overseas |
| Occurred | 11.25~11.27 |
| Disclosed | 12.2 |
| Type | Supply chain |
| Damage | Members and trainees of 43 organizations possibly leaked; about 3,800 in Aichi, 1,662 for MHLW |
| Cause | A flaw in the internal processing of a non-public API |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 11.25–11.27: Attacks continued. They were found and blocked on 12.1 and disclosed on 12.2. [Official]
- Names, emails, phones, birth dates, gender and addresses are in scope. No passwords or payment data. [Official]
- About 3,800 Aichi nursing trainees are included. On 12.25 MHLW announced 1,662 disaster nurse trainees. [Reported]

## 2. Attack Techniques

- Attackers may have abused a flaw in the internal processing of a non-public API. The company removed the function. [Official] ([manaable, first report on unauthorized access (2026.12.2, updated 12.11)](https://corp.manaable.com/news/2026/news20261202.html))
- Where we looked: manaable notice, Aichi release, @SOHO.

## 3. Prevention Checkpoints

- **Hidden APIs:** List undocumented APIs too and check per-organization rights on the server.
- **Unused functions:** Remove the code and route, not only the screen.

## References

- manaable, first report on unauthorized access (2026.12.2, updated 12.11): https://corp.manaable.com/news/2026/news20261202.html
- Aichi Prefecture, possible leak via manaable (2026.12.10): https://www.pref.aichi.jp/press-release/kojinjouhou20261210.html
- @SOHO, 1,662 disaster nurse trainees (2026.12, citing MHLW): https://atsoho.com/blog/mhlw-disaster-nurse-training-manaable-data-breach

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
