# [Incident Record] AMC Insurance Brokerage (에이엠씨손해보험중개) (insurance claim app AMC air)

> Summary: Client companies' employees' resident registration numbers, diagnoses and treatment information; scale undisclosed. Claim list and member roster files downloaded externally; path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1120-AMC-INSURANCE |
| Target | AMC Insurance Brokerage (insurance claim app AMC air) |
| Category | Domestic |
| Occurred | 11.5 |
| Disclosed | 11.20 |
| Type | Unauthorized file download from app service |
| Damage | Client companies' employees' resident registration numbers, diagnoses and treatment information; scale undisclosed |
| Cause | Claim list and member roster files downloaded externally; path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.5: There are records of AMC air's insurance claim list and member roster files being downloaded from outside between November 5 and 15. [Reported]
- 11.18: The company found this during a security check, suspended the service, preserved the logs, and reported to the relevant authorities. [Reported]
- 11.20: In a website notice, "Notice of AMC air personal information leak," it said the data could include some client company employees' names, affiliations, resident registration numbers (full or first digits), etc., and claimants' diagnoses, treatment information and accident circumstances. It did not disclose the number of people affected or the number of client companies. [Reported]

## 2. Attack Techniques

- The company only said it was investigating the intrusion path and why file downloads were possible. [Reported] ([Dailysecu (데일리시큐), [Exclusive] AMC Insurance Brokerage insurance claim app hacked… personal information including resident registration numbers, diagnoses and treatment information leaked (2026.11.20)](https://www.dailysecu.com/news/articleView.html?idxno=209643))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: original Dailysecu article; no company notice or regulator link in the article body

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check that bulk export files such as claim lists and member rosters are generated only after admin authentication and delivered only via signed URLs that expire right after creation.
- **Cause undisclosed:** Include regular security checks and retention of and alerts on download event logs in the app operation outsourcing contract, to catch exfiltration lasting over ten days early.

## References

- Dailysecu, [Exclusive] AMC Insurance Brokerage insurance claim app hacked… personal information including resident registration numbers, diagnoses and treatment information leaked (2026.11.20): https://www.dailysecu.com/news/articleView.html?idxno=209643

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
