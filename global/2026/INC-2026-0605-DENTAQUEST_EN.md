# [Incident Record] DentaQuest (US)

> Summary: SSNs, Medicaid numbers and treatment information of at least 15 million people. Path undisclosed; leaked by ShinyHunters.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0605-DENTAQUEST |
| Target | DentaQuest (US) |
| Category | Overseas |
| Occurred | 5.17 |
| Disclosed | 6.5 |
| Type | Data leak |
| Damage | SSNs, Medicaid numbers and dental treatment information of at least 15 million people |
| Cause | Unauthorized access to part of the network; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Member data of DentaQuest (a Sun Life subsidiary), one of the largest dental benefits administrators in the US, was leaked in bulk [Official].
- According to the company's notice, at least 15 million people are affected, and data going back to 2009 was still retained [Reported].
- In that ShinyHunters published the data after negotiations broke down, it follows the same pattern as the October–December overseas extortion-type leaks [Inferred].

## 2. Attack Techniques

- There was unauthorized access to part of the network from May 17 to 20, which the company learned of on May 20. [Official] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- On June 5 it disclosed 'unauthorized access to part of the network', and the same day ShinyHunters listed it on its leak site. [Official] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- The leaked items are name, address, SSN, member ID number, Medicaid and Medicare numbers, and dental and vision diagnosis, treatment and claims information. [Official] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- ShinyHunters claimed to have stolen 234GB and published it after ransom negotiations broke down. [Claimed] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- HIBP analysis found the leaked data was ASC X12 enrollment files with 2.6 million unique emails. [Reported] ([HIPAA Journal, DentaQuest data breach (2026.7)](https://www.hipaajournal.com/dentaquest-data-breach/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: HIPAA Journal, cm-alliance June 2026 incident roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the access accounts and external exfiltration paths of the storage where enrollment files (X12) accumulate.
- **Retention period:** Since data going back to 2009 was still retained, clean up enrollment files past their retention period.

## References

- HIPAA Journal, DentaQuest data breach (2026.7.23): https://www.hipaajournal.com/dentaquest-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
