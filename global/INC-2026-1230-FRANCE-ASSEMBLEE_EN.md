# [Incident Record] French National Assembly (website and elections site, France)

> Summary: Two home pages defaced and taken offline; no leak confirmed. Outsider replaced the home pages; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-FRANCE-ASSEMBLEE |
| Target | French National Assembly (website and elections site, France) |
| Category | Overseas |
| Occurred | 12.29 |
| Disclosed | 12.30 |
| Type | Defacement |
| Damage | Two home pages defaced and taken offline; no leak confirmed |
| Cause | Outsider replaced the home pages; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- Night of 12.29–12.30: The home pages of assemblee-nationale.fr and elections-legislatives.fr were replaced by a black page signed "0xRuby". [Reported]
- A maintenance page went up around 08:00. The Paris prosecutor's cyber unit is investigating. [Reported]
- The same person claims to have taken 81 million land registry records from the DGFiP. See INC-2026-1228-FRANCE-CADASTRE. [Claimed]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. Data leaks were reported, but the Assembly has not confirmed them. [Reported] ([LCP, Inquiry opened into attack on Assembly website (2026.12.30)](https://lcp.fr/actualites/le-site-internet-de-l-assemblee-nationale-victime-d-une-cyberattaque-une-enquete-a-ete))
- Where we looked: LCP, Ouest-France.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check every site that shares the same management setup. Two were hit together here.
- **Defacement checks:** Check the home page hash from outside every 5 minutes.

## References

- LCP, Inquiry opened into attack on Assembly website (2026.12.30): https://lcp.fr/actualites/le-site-internet-de-l-assemblee-nationale-victime-d-une-cyberattaque-une-enquete-a-ete
- Ouest-France, Assembly website taken offline (2026.12.30): https://www.ouest-france.fr/politique/institutions/assemblee-nationale/le-site-internet-de-lassemblee-nationale-debranche-apres-une-cyberattaque-15893060-0456-11f2-a857-f1736a6d7287

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
