# [Incident Record] Spatial Information Industry Promotion Agency (website training applications / consulting intake)

> Summary: Possible leak of applicants' names, mobile numbers and emails, scale undisclosed. Unauthorized website access, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1125-SPATIAL-INFO-AGENCY |
| Target | Spatial Information Industry Promotion Agency (공간정보산업진흥원) (website training applications / consulting intake) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.25 |
| Type | Unauthorized access |
| Damage | Possible leak of applicants' names, mobile numbers and emails, scale undisclosed |
| Cause | Unauthorized website access, method undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.24: Signs of a suspected personal data leak through unauthorized access were confirmed. [Reported]
- 11.25: A website notice disclosed a possible leak of names, mobile numbers and emails from training application and consulting intake data, and the website was switched to a temporary page. The agency said whether data was actually leaked and which items may change depending on the relevant authorities' investigation. [Reported]

## 2. Attack Techniques

- The agency's notice only said 'unauthorized access'; the specific method was not disclosed. [Reported] ([Boannews (보안뉴스), Possible personal data leak at the Spatial Information Industry Promotion Agency under the Ministry of Land (2026.11.26)](https://www.boannews.com/news/articleView.html?idxno=147573))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Boannews; agency notice (unconfirmed)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start vulnerability checks with the admin functions and file upload/lookup functions of the training application and consulting intake boards.
- **Cause undisclosed:** Set a retention period for personal data of completed applicants and destroy it periodically.

## References

- Boannews, Possible personal data leak at the Spatial Information Industry Promotion Agency under the Ministry of Land (2026.11.26): https://www.boannews.com/news/articleView.html?idxno=147573

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
