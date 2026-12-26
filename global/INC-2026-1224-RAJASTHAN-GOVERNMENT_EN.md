# [Incident Record] Rajasthan state government websites (India)

> Summary: 121 government sites down; property registration and e-filing disrupted. Taken offline after a ransomware threat was detected, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-RAJASTHAN-GOVERNMENT |
| Target | Rajasthan state government websites (India) |
| Category | Overseas |
| Occurred | 12.24 detected |
| Disclosed | 12.24 |
| Type | Service outage |
| Damage | 121 government sites down; property registration and e-filing disrupted |
| Cause | Taken offline after a ransomware threat was detected, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Rajasthan detected a ransomware threat on Dec 24 and shut down state data center systems as a precaution. The 121 affected sites cover 58 departments, 28 boards and corporations, and 41 districts. [Reported]
- Property registration and e-filing stalled. Many sites were still down on the morning of Dec 26 and are being restored in phases after security checks. [Reported]
- The state said it stopped the attempt early and that no data was stolen. No actual encryption has been confirmed. [Reported]

## 2. Attack Techniques

- The state said it acted amid fears of ransomware attacks on Microsoft-based platforms worldwide. [Reported] ([The Week, Rajasthan govt websites still offline after Microsoft ransomware scare (2026.12)](https://www.theweek.in/news/sci-tech/2026/12/26/rajasthan-government-websites-offline-microsoft.html))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([The Week, Rajasthan govt websites still offline after Microsoft ransomware scare (2026.12)](https://www.theweek.in/news/sci-tech/2026/12/26/rajasthan-government-websites-offline-microsoft.html))
- Where we looked: The Hawk, The Week.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, start with emergency patches and web shell checks on internet-facing Microsoft servers.
- **Segment shutdowns:** Split department sites in a shared data center into zones so that one threat does not force a full shutdown.
- **Fallback channel:** For deadline-bound work such as registration and filing, set temporary channels and extension rules in advance.

## References

- The Hawk, Rajasthan cyberattack: 121 websites of state govt down for second day (2026.12.25): https://www.thehawk.in/news/states-and-uts/rajasthan/rajasthan-cyberattack-121-websites-of-state-govt-down-for-second-day-minister-terms-hacking-major-conspiracy
- The Week, Rajasthan govt websites still offline after Microsoft ransomware scare (2026.12.26): https://www.theweek.in/news/sci-tech/2026/12/26/rajasthan-government-websites-offline-microsoft.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
