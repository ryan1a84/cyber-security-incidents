# [Incident Record] CareCloud (USA)

> Summary: Healthcare IT company's single EHR environment down for 8 hours, patient data exfiltrated. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0330-CARECLOUD |
| Target | CareCloud (USA) |
| Category | Overseas |
| Occurred | 3.16 |
| Disclosed | 3.30 |
| Type | Data leak |
| Damage | One electronic health record (EHR) environment down for 8 hours, patient data exfiltrated |
| Cause | Illegal access, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Healthcare IT company CareCloud said in an SEC filing that a hacker accessed its IT infrastructure on March 16 [Official].
- One of six electronic health record (EHR) environments suffered an outage of about 8 hours; it is an environment holding patient records of client healthcare providers [Official].
- The number affected is under investigation, so the scale was recorded as 'Small (undisclosed)'. The disclosure date is based on the first report; the 8-K filing date could not be confirmed [Inferred].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([BleepingComputer, Healthcare tech firm CareCloud says hackers stole patient data (2026.3)](https://www.bleepingcomputer.com/news/security/healthcare-tech-firm-carecloud-says-hackers-stole-patient-data/))
- Where we looked: BleepingComputer report covering CareCloud's SEC filing. There was also no claim of responsibility by a ransomware group. [Reported] ([BleepingComputer, Healthcare tech firm CareCloud says hackers stole patient data (2026.3)](https://www.bleepingcomputer.com/news/security/healthcare-tech-firm-carecloud-says-hackers-stole-patient-data/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** In environments operating EHRs for multiple healthcare providers in one place, separate networks and admin accounts per client so that a breach in one does not spread.
- **Exfiltration detection:** Raise real-time alerts on bulk queries and external transfers from the EHR DB.

## References

- BleepingComputer, Healthcare tech firm CareCloud says hackers stole patient data (2026.3.30): https://www.bleepingcomputer.com/news/security/healthcare-tech-firm-carecloud-says-hackers-stole-patient-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
