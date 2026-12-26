# [Incident Record] Tauron (power and heating utility, Poland)

> Summary: Data on a significant share of customers may be stolen (count undisclosed). Unauthorized access to customer records, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-TAURON |
| Target | Tauron (power and heating utility, Poland) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.17 |
| Type | Data leak |
| Damage | Data on a significant share of customers may be stolen (count undisclosed) |
| Cause | Unauthorized access to customer records, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On Dec 17 a significant number of Tauron customer records were accessed without authorization. [Reported]
- Payments on its website and app were suspended for a time; the government said its operations were not at risk. [Reported]
- Orlen was hit the same day, but there is no evidence linking the two. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption))
- Where we looked: Dark Reading.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with alerts on bulk queries and downloads from customer databases and reissue of external accounts and sessions.
- **Phishing notice:** Tell affected customers which fields leaked and where to report suspicious contacts.
- **Segment operations:** Separate payment, logistics and production systems from office IT so core services keep running when office systems are shut down.

## References

- Dark Reading, Hackers Hit 2 Polish Energy Companies, Cause Disruption (2026.12.18): https://www.darkreading.com/cyberattacks-data-breaches/hackers-hit-2-polish-energy-companies-disruption

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
