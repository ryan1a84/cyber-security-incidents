# [Incident Record] UNM Health (USA)

> Summary: Ambulances diverted for about 2 hours, same-day outpatient appointments and surgeries canceled. Undisclosed (claimed by the BYOD group).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1026-UNM-HEALTH |
| Target | UNM Health (USA) |
| Category | Overseas |
| Occurred | 10.26 |
| Disclosed | 10.26 |
| Type | Ransomware |
| Damage | Ambulances diverted for about 2 hours, same-day outpatient appointments and surgeries canceled |
| Cause | Undisclosed (claimed by the BYOD group) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- UNM Health, the University of New Mexico's hospital system, lost access to key electronic systems due to a cyberattack [Official].
- On October 26 it diverted ambulances to other hospitals for about 2 hours and canceled same-day outpatient appointments and outpatient surgeries [Reported].

## 2. Attack Techniques

- UNM Health said the attack blocked access to core electronic systems, so it temporarily limited new patient admissions. [Official] ([HIPAA Journal, University of New Mexico Health System Diverts Ambulances Due to Ransomware Attack (2026.10)](https://www.hipaajournal.com/university-new-mexico-health-system-cyberattack/))
- The BYOD group claimed to have taken over 36,000 systems at the UNM main campus and UNM Health, then offered to provide a decryption key, saying it had not known they were live clinical systems. [Claimed] ([HIPAA Journal, University of New Mexico Health System Diverts Ambulances Due to Ransomware Attack (2026.10)](https://www.hipaajournal.com/university-new-mexico-health-system-cyberattack/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: HIPAA Journal, security media search. [Reported] ([HIPAA Journal, University of New Mexico Health System Diverts Ambulances Due to Ransomware Attack (2026.10)](https://www.hipaajournal.com/university-new-mexico-health-system-cyberattack/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking accounts and network boundaries shared by the hospital and the university.
- **Care continuity:** Drill paper-based procedures so the emergency department keeps running even when electronic systems stop.

## References

- HIPAA Journal, University of New Mexico Health System Diverts Ambulances Due to Ransomware Attack (2026.10.28): https://www.hipaajournal.com/university-new-mexico-health-system-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
