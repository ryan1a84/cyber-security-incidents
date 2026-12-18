# [Incident Record] Korea Financial Investment Association (member firm work management system)

> Summary: Names, mobile numbers, emails, etc. of 16 member-firm staff. External intrusion into the work management system, specific path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1130-KOFIA |
| Target | Korea Financial Investment Association (금융투자협회) (member firm work management system) |
| Category | Domestic |
| Occurred | 11.27 |
| Disclosed | 11.30 |
| Type | External hacking (path undisclosed) |
| Damage | Names, mobile numbers, emails, etc. of 16 member-firm staff |
| Cause | External intrusion into the work management system, specific path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.27: From the 27th through the weekend, there was an external hacking attack on the work management system through which member firms submit statistical data and the like. [Reported]
- 11.30: KOFIA confirmed the leak of names, mobile numbers, email addresses and company phone numbers of 16 member-firm staff and reported it to the Financial Supervisory Service (FSS). Resident registration numbers and passwords were reportedly not included. [Reported]
- 11.30: Around the same time, incidents in the financial investment industry followed one another, after the Korea Exchange (malware inserted into its listing disclosure system on 11.27, 138 people). [Reported]

## 2. Attack Techniques

- There are reports that it is presumed to be an AI-assisted attack, but the specific intrusion path has not been confirmed. [Reported] ([MTN, Hacking attempt on the Korea Financial Investment Association too… data of 16 people leaked (2026.11.30)](https://news.mtn.co.kr/article/2026113016181952464))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: MTN report; KOFIA-related search (Herald and Dealsite listings)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review externally exposed pages and upload functions of the work management system for member firms, and apply additional authentication to staff accounts.
- **Cause undisclosed:** During periods of chained attacks on the financial investment industry, catch bulk queries and downloads of staff data with real-time alerts.

## References

- MTN, Hacking attempt on the Korea Financial Investment Association too… data of 16 people leaked (2026.11.30): https://news.mtn.co.kr/article/2026113016181952464

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
