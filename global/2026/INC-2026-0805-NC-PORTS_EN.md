# [Incident Record] North Carolina State Ports Authority (USA)

> Summary: Wilmington, Morehead City and Charlotte ports run manually. Attack on IT systems, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0805-NC-PORTS |
| Target | North Carolina State Ports Authority (USA) |
| Category | Overseas |
| Occurred | 8.4 |
| Disclosed | 8.5 |
| Type | Service disruption |
| Damage | Wilmington, Morehead City and Charlotte ports run manually |
| Cause | Attack on IT systems, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On the night of August 4 the North Carolina State Ports Authority's IT systems were attacked, disrupting operations at three port facilities, and gate processing was switched to manual [Official]. It said there were no signs of sensitive data leakage.

## 2. Attack Techniques

- After discovering the attack it activated its cybersecurity contingency plan and coordinated with the state Department of Transportation, the state IT department and the US Coast Guard. [Official] ([WECT, Cyberattack disrupts operations at NC Ports in Wilmington, Morehead City and Charlotte (2026.08)](https://www.wect.com/2026/08/05/cyberattack-disrupts-operations-nc-ports-wilmington-morehead-city-charlotte/))
- The Port of Wilmington delayed opening and processed gates manually; the intrusion was contained, but no recovery timeline was given. [Official] ([WECT, Cyberattack disrupts operations at NC Ports in Wilmington, Morehead City and Charlotte (2026.08)](https://www.wect.com/2026/08/05/cyberattack-disrupts-operations-nc-ports-wilmington-morehead-city-charlotte/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: WECT report (citing the Ports Authority spokesperson's statement).

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check external access devices (VPN, remote access) and admin accounts.
- **Availability:** Verify through drills the manual fallback procedures for gate and cargo handling and the separation of IT and operational networks.

## References

- WECT, Cyberattack disrupts operations at NC Ports in Wilmington, Morehead City and Charlotte (2026.08.05): https://www.wect.com/2026/08/05/cyberattack-disrupts-operations-nc-ports-wilmington-morehead-city-charlotte/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
