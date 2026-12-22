# [Incident Record] Enterin (demo website)

> Summary: 7,006 personal data records of employees, business partners, etc. Malware inserted into a demo website; old directories had been left on the site.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-ENTERIN |
| Target | Enterin (엔터인) (demo website) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.16 |
| Type | Website malware insertion |
| Damage | 7,006 personal data records of employees, business partners, etc. |
| Cause | Malware inserted into a demo website; old directories had been left on the site |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.24: The company confirmed that external hacking had inserted malware into one demo website it operates. [Reported]
- 10.26: It notified affected people by email: 4,055 records on this day and 2,951 on the 27th. [Reported]
- 11.16: It posted a personal data leak notice on its website, stating that it had reported to KISA and requested an investigation by the Daegu Metropolitan Police Agency's cybercrime investigation unit, and explaining that customers' ERP (EntMan-Pro, etc.) was unaffected. [Reported]
- 12.1: It was reported that the leaked data included a mail account directory, 2012–2015 bulk mailing lists, lists of partner and agency contacts and an internal address book. The number of people after removing duplicates was not disclosed. [Reported]

## 2. Attack Techniques

- External hacking inserted malware into one demo website. The malware type and exploited vulnerability were not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] ERP software company Enterin hacked… 7,000+ personal data records of employees, partners, etc. leaked (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209877))
- The leaked data included old internal directories such as 2012–2015 bulk mailing lists and an internal address book. How personal data came to be stored on the demo website was not disclosed. [Reported] ([Dailysecu, [Exclusive] ERP software company Enterin hacked… 7,000+ personal data records of employees, partners, etc. leaked (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209877))
- The company said it deleted the malware, blocked the attack IPs and proxy IPs, checked the website for vulnerabilities and strengthened IPS and monitoring. [Reported] ([Dailysecu, [Exclusive] ERP software company Enterin hacked… 7,000+ personal data records of employees, partners, etc. leaked (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209877))

## 3. Prevention Checkpoints

- **Demo/test sites:** Review upload and admin functions on externally exposed demo sites and take down unused sites (based on inferred path).
- **Web server integrity:** Add web root file change monitoring and web shell detection to catch malware insertion right away.
- **Old directories:** Find and destroy address books and mailing lists left on demo/external servers, and do not put real data in demo environments.

## References

- Dailysecu, [Exclusive] ERP software company Enterin hacked… 7,000+ personal data records of employees, partners, etc. leaked (2026.12.1): https://www.dailysecu.com/news/articleView.html?idxno=209877

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
