# [Incident Record] Kobay Auction (코베이옥션) (admin site)

> Summary: Member names, IDs, contact numbers and emails; scale undisclosed. Abnormal external access to the admin site; web vulnerabilities remediated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1021-KOBAY-AUCTION |
| Target | Kobay Auction (admin site) |
| Category | Domestic |
| Occurred | 10.19 |
| Disclosed | 10.21 |
| Type | Unauthorized admin page access |
| Damage | Member names, IDs, contact numbers and emails; scale undisclosed |
| Cause | Abnormal external access to the admin site; web vulnerabilities remediated |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.19: There was abnormal external access to the admin site, and the investigation confirmed that the full member information list had been viewed. [Official]
- 10.21: An apology notice was posted on the website in the CEO's name. Name, ID, phone number and email were affected, passwords were not, and the number of people was not disclosed. [Official]
- 10.21: It was reported that the company blocked IPs and external access, checked and fixed website vulnerabilities, and reported to the relevant authorities. [Reported]

## 2. Attack Techniques

- The admin site was accessed abnormally from outside and the full member information list was viewed; the company then checked and fixed website vulnerabilities. The intrusion method was not disclosed. [Reported] ([Vegan News (비건뉴스), [Exclusive] Kobay Auction apologizes for personal information leak… 'full member information list viewed' (2026.10.21)](https://www.vegannews.co.kr/news/article.html?no=395194))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Vegan News; Edaily (이데일리) search (original not found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Move the admin site so it cannot be opened directly from outside, behind access IP restrictions or a VPN, and add two-step authentication to admin login.
- **Cause undisclosed:** Log full member list lookups and downloads on the admin screen and raise alerts on bulk lookups.

## References

- Vegan News, [Exclusive] Kobay Auction apologizes for personal information leak… 'full member information list viewed' (2026.10.21): https://www.vegannews.co.kr/news/article.html?no=395194

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
