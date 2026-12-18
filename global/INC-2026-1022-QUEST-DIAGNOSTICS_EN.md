# [Incident Record] Quest Diagnostics (clinical laboratory, US)

> Summary: Patient records accessed in the test ordering and results system of Quest, the largest US clinical laboratory. Scale and path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1022-QUEST-DIAGNOSTICS |
| Target | Quest Diagnostics (clinical laboratory, US) |
| Category | Overseas |
| Occurred | 10.21 |
| Disclosed | 10.22 |
| Type | Data leak |
| Damage | Patient records accessed in the test ordering and results lookup system |
| Cause | Unauthorized access to the Quanum LSM system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Quest Diagnostics learned of unauthorized access to its Quanum LSM system on October 21 and disclosed it in an 8-K (Item 8.01) [Official].
- Quanum LSM is the system client organizations use to order tests and view results, and the company believes an outsider accessed some patient records [Official].
- The full scope is under investigation, and the company said there was no major disruption to business operations [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The filing only says 'unauthorized access' and does not disclose the intrusion method or whether a vendor/partner was involved. [Official] ([Quest Diagnostics, Form 8-K Item 8.01 (SEC, 2026.10.22)](https://www.sec.gov/Archives/edgar/data/0001022079/000094787126000941/ss6979200_8k.htm))
- Where we looked: Quest Diagnostics SEC 8-K filing.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking account MFA and per-organization lookup scope limits on the test ordering and results portal used by client organizations.
- **Bulk lookups:** Block and alert when an organization's account views more patient results than usual.

## References

- Quest Diagnostics, Form 8-K Item 8.01 (SEC, 2026.10.22): https://www.sec.gov/Archives/edgar/data/0001022079/000094787126000941/ss6979200_8k.htm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
