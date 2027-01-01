# [Incident Record] Georgia water utilities Columbus Water Works and Clayton County Water Authority (USA)

> Summary: Columbus Water Works, serving 260,000 people, confirmed a breach. Nearby Clayton County is investigating whether a service outage was caused by an attack.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0804-GA-WATER-UTILITIES |
| Target | Georgia water utilities Columbus Water Works and Clayton County Water Authority (USA) |
| Category | Overseas |
| Occurred | Late 2026.7 |
| Disclosed | 8.4 |
| Type | OT attack |
| Damage | Columbus breach confirmed (no impact on water supply); Clayton investigating partial water outage |
| Cause | Path undisclosed; presumed Iran-linked attack targeting externally exposed PLCs |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- Columbus Water Works (serving 260,000+ people) said it was breached in the week before August 4, and that water supply was not affected [Official].
- Clayton County Water Authority (serving 250,000+ people) said a service disruption in the week before August 3 caused water outages in some areas and that it was investigating the possibility of a cyberattack [Official].
- Both said tap water was safe [Official].
- On the same day (7.27) Coweta County Water and Sewerage Authority’s controls were also breached. Attackers came in over cellular links and changed passwords, and staff ran the system by hand. Service to over 31,000 customers and customer data were not affected. [Reported]

## 2. Attack Techniques

- On July 30 CISA issued an alert saying attacks targeting PLCs in the water and wastewater sector had increased sharply, and that attackers changed passwords to lock out operators and changed IPs to disconnect PLCs. [Official] ([AJC, Georgia water systems were hacked; were minicomputers the way in? (2026.8)](https://www.ajc.com/business/2026/08/georgia-water-systems-were-hacked-were-mini-computers-the-way-in/))
- A circular from a Georgia water professionals' association attributed the attacks to Iran-linked actors. [Reported] ([AJC, Georgia water systems were hacked; were minicomputers the way in? (2026.8)](https://www.ajc.com/business/2026/08/georgia-water-systems-were-hacked-were-mini-computers-the-way-in/))
- Neither utility confirmed the intrusion path, and Clayton said it could not confirm whether PLCs were involved. [Reported] ([AJC, Georgia water systems were hacked; were minicomputers the way in? (2026.8)](https://www.ajc.com/business/2026/08/georgia-water-systems-were-hacked-were-mini-computers-the-way-in/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: AJC (citing utilities' statements and the CISA alert), cm-alliance August roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check whether water facility PLCs and HMIs are directly exposed to the internet, and change default passwords.
- **Damage reduction:** Prepare procedures and backup configurations so that operations can be switched to manual on site even if PLC passwords or IPs are changed.

## References

- The Atlanta Journal-Constitution, Georgia water systems were hacked. Were minicomputers the way in? (2026.8.5): https://www.ajc.com/business/2026/08/georgia-water-systems-were-hacked-were-mini-computers-the-way-in/
- DysruptionHub, Hackers accessed Coweta County water controls (2026.8.7): https://dysruptionhub.com/coweta-county-water-cyberattack-georgia/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
