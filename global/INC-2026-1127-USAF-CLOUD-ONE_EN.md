# [Incident Record] US Air Force (Cloud One platform, US)

> Summary: Control plane breached; app migration and updates halted; data theft not established. Software flaw gave access to the control plane.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-USAF-CLOUD-ONE |
| Target | US Air Force (Cloud One platform, US) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.27 |
| Type | Vulnerability exploitation |
| Damage | Control plane breached; app migration and updates halted; data theft not established |
| Cause | Software flaw gave access to the control plane |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 11.27: Reuters reported it. It was found within about a month during an upgrade. AP dates the break-in to early 2026. [Reported]
- The platform runs personnel, pay, logistics and maintenance apps. Migration and updates were halted. [Reported]
- An AP source said no mission-critical or classified system was affected. The Air Force would not discuss specific systems. [Reported]

## 2. Attack Techniques

- A source said a software flaw led to the control plane. The flaw has not been identified. [Reported] ([Reuters (Insurance Journal), Hackers Breach Air Force Cloud One Platform (2026.11.30)](https://www.insurancejournal.com/news/national/2026/11/30/893864.htm))
- Where we looked: Reuters (via Insurance Journal), AP (via SecurityWeek).

## 3. Prevention Checkpoints

- **Control plane:** Patch cloud consoles and deployment tools first and isolate access to them.
- **Patching during incidents:** Keep a separate path for urgent patches during an investigation.

## References

- Reuters (Insurance Journal), Hackers Breach Air Force Cloud One Platform (2026.11.30): https://www.insurancejournal.com/news/national/2026/11/30/893864.htm
- AP (SecurityWeek), Hackers got into the Air Force cloud computing system (2026.11.29): https://www.securityweek.com/hackers-got-into-the-air-force-cloud-computing-system-but-critical-parts-not-impacted/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
