# [Incident Record] University of Mississippi Medical Center UMMC (US)

> Summary: About 36 clinics statewide closed, scheduled surgeries cancelled. Ransomware; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0219-UMMC |
| Target | University of Mississippi Medical Center UMMC (US) |
| Category | Overseas |
| Occurred | 2.19 |
| Disclosed | 2.19 |
| Type | Ransomware |
| Damage | About 36 clinics statewide closed, scheduled surgeries cancelled |
| Cause | Ransomware; intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The University of Mississippi Medical Center (UMMC) closed about 36 clinics statewide and cancelled scheduled surgeries and procedures due to a ransomware attack [Reported]. Hospitals and emergency rooms stayed open, but the electronic health record (EHR) system went down and care was provided using manual records [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- Clinics were closed from Thursday (February 19), and closures continued on Friday. [Reported] ([SecurityWeek (AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2)](https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/))
- A vice chancellor said 'many systems' were affected and that medical staff were writing down information by hand. [Official] ([SecurityWeek (AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2)](https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/))
- There was communication with the attackers, but the demands were not disclosed; it is being investigated together with the FBI. [Reported] ([SecurityWeek (AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2)](https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/))
- It said it was restoring network systems taken down as a precaution while checking whether patient information was leaked. [Reported] ([SecurityWeek (AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2)](https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/))
- Where we looked: AP article (republished by SecurityWeek), CM-Alliance February roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check remote access devices, VPN and admin accounts, and separate EHR servers from the business network.
- **Continuity of care:** Rehearse in advance manual-record care assuming an EHR outage, and procedures for contacting time-sensitive patients such as those on chemotherapy.

## References

- SecurityWeek (AP), Mississippi Hospital System Closes All Clinics After Ransomware Attack (2026.2): https://www.securityweek.com/mississippi-hospital-system-closes-all-clinics-after-ransomware-attack/amp/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches & Ransomware Attacks (2026.3): https://cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
