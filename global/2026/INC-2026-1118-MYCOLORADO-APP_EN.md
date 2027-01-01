# [Incident Record] State of Colorado myColorado app (US)

> Summary: ID, vehicle registration and insurance card documents uploaded by about 100,000 people. Unauthorized access to the AWS environment, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-MYCOLORADO-APP |
| Target | State of Colorado myColorado app (US) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.18 |
| Type | Data leak |
| Damage | ID, vehicle registration and insurance card documents uploaded by about 100,000 people |
| Cause | Unauthorized access to the AWS environment, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Colorado's Office of Information Technology (OIT) confirmed unauthorized access to the state digital ID app myColorado and took the app down [Official].
- Photos and PDFs of IDs, vehicle registrations and insurance cards uploaded by about 100,000 of its roughly 2.1 million users are within the affected scope; payment information is not involved [Official].

## 2. Attack Techniques

- The breach came to light when the attacker tripped automated threat detection in the AWS environment. [Reported] ([SecurityWeek, 100,000 Potentially Impacted by Colorado Data Breach (2026.11)](https://www.securityweek.com/100000-potentially-impacted-by-colorado-data-breach/))
- The app was suspended on November 18 and individual notifications began on November 30. [Reported] ([Strobes, November 2026 Data Breaches and What Was Exposed (2026.12)](https://strobes.co/blog/top-data-breaches-november-2026/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: SecurityWeek, Strobes November roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the app backend's permissions to the document storage bucket and AWS access keys.
- **Document storage:** Encrypt ID copies with a separate key and separate them from permissions used for in-app display.

## References

- SecurityWeek, 100,000 Potentially Impacted by Colorado Data Breach (2026.11.27): https://www.securityweek.com/100000-potentially-impacted-by-colorado-data-breach/
- Strobes, November 2026 Data Breaches and What Was Exposed (2026.12): https://strobes.co/blog/top-data-breaches-november-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
