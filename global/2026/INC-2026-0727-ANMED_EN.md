# [Incident Record] AnMed (US)

> Summary: Malware infection at a South Carolina healthcare chain. Oncology and imaging services halted, scheduled procedures canceled, 72-hour extortion reported.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0727-ANMED |
| Target | AnMed (US) |
| Category | Overseas |
| Occurred | 7.26 |
| Disclosed | 7.27 |
| Type | Ransomware |
| Damage | Outpatient services such as oncology and imaging halted, scheduled procedures canceled |
| Cause | Network malware infection, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- AnMed, a healthcare chain in South Carolina, US, said on July 26 (Sunday) that malware had caused a network outage [Official].
- The next day, oncology and radiation services, imaging and outpatient clinics were closed and scheduled procedures were canceled. The emergency department, labs and others remained in operation.

## 2. Attack Techniques

- The company said it was experiencing "a cybersecurity disruption related to malware affecting its network." [Official] ([Healthcare IT News, AnMed given 72 hours to respond to demands in ransomware incident (2026.07)](https://www.healthcareitnews.com/news/anmed-given-72-hours-respond-demands-ransomware-incident))
- Patients said blue screens appeared on hospital PCs, and IT systems and internet access went down. [Reported] ([Healthcare IT News, AnMed given 72 hours to respond to demands in ransomware incident (2026.07)](https://www.healthcareitnews.com/news/anmed-given-72-hours-respond-demands-ransomware-incident))
- Accounts were reported of a demand saying "if you don't pay within 72 hours, the information will be released." The company did not confirm this. [Reported] ([Healthcare IT News, AnMed given 72 hours to respond to demands in ransomware incident (2026.07)](https://www.healthcareitnews.com/news/anmed-given-72-hours-respond-demands-ransomware-incident))
- Where we looked: Healthcare IT News, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check the patch status of remote access equipment and externally exposed servers, and multi-factor authentication on administrator accounts.
- **Care continuity:** Rehearse in advance paper-based procedures to continue emergency and essential care even if IT systems stop.

## References

- Healthcare IT News, AnMed given 72 hours to respond to demands in ransomware incident (2026.7.27): https://www.healthcareitnews.com/news/anmed-given-72-hours-respond-demands-ransomware-incident
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
