# [Incident Record] US Department of Homeland Security information sharing network (DHS HSIN, US)

> Summary: Breach of HSIN, the DHS unclassified information sharing network also used for World Cup security. Server intrusion in May–June reported.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0701-DHS-HSIN |
| Target | US Department of Homeland Security information sharing network (DHS HSIN, US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.1 |
| Type | Data leak |
| Damage | Information sharing network server breached; leak scope undisclosed |
| Cause | Exploitation of a weakness in a legacy information sharing environment; details undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The US Department of Homeland Security (DHS) confirmed a cyber incident in "a certain unclassified legacy information sharing environment" [Official].
- HSIN is a network federal and local agencies use to share information on major events and disaster response, and it is also being used for security at the World Cup held in the US.
- The disclosure date 7.1 is based on CM-Alliance's July roundup.

## 2. Attack Techniques

- DHS said it isolated the affected systems, took measures to close the weakness, and is conducting a forensic investigation. [Official] ([TechCrunch, US government says it got hacked again (2026.07)](https://techcrunch.com/2026/07/02/us-government-says-it-got-hacked-again/))
- Citing a Nextgov report, it said the attacker intruded into HSIN servers from late May to early June. [Reported] ([TechCrunch, US government says it got hacked again (2026.07)](https://techcrunch.com/2026/07/02/us-government-says-it-got-hacked-again/))
- What and how much was taken, and who the attacker is, have not been disclosed. [Reported] ([TechCrunch, US government says it got hacked again (2026.07)](https://techcrunch.com/2026/07/02/us-government-says-it-got-hacked-again/))
- Where we looked: TechCrunch, CM-Alliance July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the patch status and external exposure of legacy information sharing systems in operation.
- **Detection:** Since it took about a month from intrusion to disclosure, collect and review logs centrally for legacy servers too.

## References

- TechCrunch, US government says it got hacked again (2026.7.2): https://techcrunch.com/2026/07/02/us-government-says-it-got-hacked-again/
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
