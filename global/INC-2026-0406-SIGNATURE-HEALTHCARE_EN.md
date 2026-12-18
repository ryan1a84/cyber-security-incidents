# [Incident Record] Signature Healthcare (Brockton Hospital, USA)

> Summary: Ambulance diversion, electronic health records down. Network breach, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0406-SIGNATURE-HEALTHCARE |
| Target | Signature Healthcare (Brockton Hospital, USA) |
| Category | Overseas |
| Occurred | 4.6 |
| Disclosed | 4.6 |
| Type | Service outage |
| Damage | Ambulance diversion, electronic health records down, prescriptions could not be filled |
| Cause | Network breach, path undisclosed (ransomware claimed) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Signature Healthcare, which runs Brockton Hospital in Massachusetts, went into downtime care due to a network breach, diverting ambulances from the emergency department and halting pharmacy dispensing [Official/Reported]. A ransomware group claimed responsibility, but the hospital did not confirm it [Claimed].

## 2. Attack Techniques

- On April 6 it found suspicious activity on part of the network, began incident response and switched to downtime procedures. [Official] ([SecurityWeek, Massachusetts Hospital Diverts Ambulances as Cyberattack Causes Disruption (2026.4.8)](https://www.securityweek.com/massachusetts-hospital-diverts-ambulances-as-cyberattack-causes-disruption/amp/))
- Emergency ambulances were diverted to other hospitals, chemotherapy infusion appointments were canceled, and the pharmacy could not fill prescriptions. [Reported] ([SecurityWeek, Massachusetts Hospital Diverts Ambulances as Cyberattack Causes Disruption (2026.4.8)](https://www.securityweek.com/massachusetts-hospital-diverts-ambulances-as-cyberattack-causes-disruption/amp/))
- With electronic health records and the patient portal down, care was provided on paper, and as of April 15 downtime operations were planned for another two weeks. [Reported] ([HIPAA Journal, Progress of the Signature Healthcare Brockton Hospital cyberattack (2026.4.15)](https://www.hipaajournal.com/signature-healthcare-brockton-hospital-cyberattack/))
- Ransomware group Anubis claimed on April 9 to have extracted 2TB including patient data, but the hospital did not confirm it. [Claimed] ([HIPAA Journal, Progress of the Signature Healthcare Brockton Hospital cyberattack (2026.4.15)](https://www.hipaajournal.com/signature-healthcare-brockton-hospital-cyberattack/))
- The intrusion method and vulnerability type are undisclosed
- Where we looked: SecurityWeek and HIPAA Journal reports

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking patch and account status of remote access (VPN, remote desktop) and externally exposed devices.
- **Continuity of care:** Train on downtime procedures and offline backups that keep emergency and pharmacy work going even when electronic health records are down.

## References

- SecurityWeek, Massachusetts Hospital Diverts Ambulances as Cyberattack Causes Disruption (2026.4.8): https://www.securityweek.com/massachusetts-hospital-diverts-ambulances-as-cyberattack-causes-disruption/amp/
- HIPAA Journal, Progress of the Signature Healthcare Brockton Hospital cyberattack (2026.4.15): https://www.hipaajournal.com/signature-healthcare-brockton-hospital-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
