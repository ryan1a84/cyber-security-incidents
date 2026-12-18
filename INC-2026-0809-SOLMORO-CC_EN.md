# [Incident Record] Hanil Leisure (한일레저) (Solmoro CC (솔모로CC))

> Summary: Customer names, mobile numbers, dates of birth, emails, user IDs and IPs; scale undisclosed. External hacking (path undisclosed); attacking IP blocked right after detection.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0809-SOLMORO-CC |
| Target | Hanil Leisure (Solmoro CC) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 8.9 |
| Type | External hacking |
| Damage | Customer names, mobile numbers, dates of birth, emails, user IDs and IPs; scale undisclosed |
| Cause | External hacking (path undisclosed); attacking IP blocked right after detection |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.6: At around 2 p.m., the company confirmed that customer personal information had leaked due to hacking and blocked the IP in question. It reported to the PIPC and KISA. [Official]
- 8.9: It posted a notice of the leak on its website, stating that 7 items were leaked. [Official]
- 8.23: In a text-message notification, it corrected the leaked items to 6: name, mobile phone number, date of birth, email, user ID and IP, and said it had reported the case to the Korean National Police Agency's National Office of Investigation as a cyber hacking crime and that an investigation is under way. [Reported]

## 2. Attack Techniques

- The company did not disclose the hacking path; it said only that, right after detection, it blocked the IP, conducted a full inspection, added an intrusion prevention system and set up 24-hour monitoring. [Reported] ([Boannews (보안뉴스), Solmoro CC: "6 items of customer personal information leaked... reported immediately, under investigation" (2026.8.23)](https://www.boannews.com/news/articleView.html?idxno=145355))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: general search on Solmoro CC hacking; Boannews 8.23 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Run vulnerability assessments on the member login and reservation web services, and raise real-time alerts on bulk lookups from a single IP.
- **Cause undisclosed:** Set retention periods for access records such as user IDs and IPs, and purge them periodically.

## References

- Boannews, Solmoro CC: "6 items of customer personal information leaked... reported immediately, under investigation" (2026.8.23): https://www.boannews.com/news/articleView.html?idxno=145355

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
