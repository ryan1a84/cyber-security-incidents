# [Incident Record] Vera C. Rubin Observatory (research platform, US-funded)

> Summary: Data platform for scientists offline; leak status undisclosed. Compromise involving Google resources; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-RUBIN-OBSERVATORY |
| Target | Vera C. Rubin Observatory (research platform, US-funded) |
| Category | Overseas |
| Occurred | 12.24 |
| Disclosed | 12.24 |
| Type | Service disruption |
| Damage | Data platform for scientists offline; leak status undisclosed |
| Cause | Compromise involving Google resources; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.24: The research platform was taken fully offline. The telescope in Chile kept observing. [Reported]
- Compromised systems are being wiped and rebuilt from a trusted source. No restoration date was set as of 12.29. [Reported]
- The facility is funded by the US National Science Foundation and Department of Energy. [Reported]

## 2. Attack Techniques

- The observatory said its Google resources were involved. The intrusion method is undisclosed. [Reported] ([DysruptionHub, Rubin Observatory research platform offline (2026.12.29)](https://dysruptionhub.com/rubin-observatory-data-outage/))
- Where we looked: DysruptionHub.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep cloud environments reproducible from code so they can be wiped and rebuilt.
- **Research platforms:** Separate user code areas and operations rights into different projects.

## References

- DysruptionHub, Rubin Observatory research platform offline (2026.12.29): https://dysruptionhub.com/rubin-observatory-data-outage/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
