# [Incident Record] The Korea Economic Daily (한국경제신문) (KED Global)

> Summary: 4,699 members and 44,293 newsletter subscribers (48,992 records), including job titles and affiliations. Malware installed on a cloud server; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-HANKYUNG-KED-GLOBAL |
| Target | The Korea Economic Daily (한국경제신문) (KED Global) |
| Category | Domestic |
| Occurred | 12.7 |
| Disclosed | 12.18 |
| Type | Malware on cloud server |
| Damage | 48,992 records (4,699 members, 44,293 subscribers); name, email, job title, affiliation |
| Cause | Cloud server attacked and malware installed; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.7 around 04:00: An attack began on the cloud server used by the English news platform KED Global, and malware was installed. [Reported]
- 12.15–12.16: Personal data was sent out. The company noticed at around 21:00 on 12.16, about nine days after the first attack. [Reported]
- 12.18: It posted an apology and notified people by email. It reported to KISA and the Personal Information Protection Commission. [Reported]
- Leaked items: for members, name, email, country, paid status, sign-up verification data, last login, sign-up date and subscription status, plus for some members company, job title, business type, asset class, work email and reason for downloading material; for subscribers, name, email and country. 48,992 is a simple sum and overlap was not disclosed. The company said encrypted passwords, card data and payment passwords were not included. [Reported]
- 12.21: Hankyung.com (한경닷컴) separately announced abnormal access to its integrated member system on the same day, 12.7 ([INC-2026-1221-HANKYUNG-COM](INC-2026-1221-HANKYUNG-COM_EN.md)). Reports do not say whether the two are one attack. [Inferred]

## 2. Attack Techniques

- The attacker hit the cloud server and installed malware. The intrusion path and the flaw used were not disclosed. [Reported] ([Dailysecu (데일리시큐), Korea Economic Daily's English platform KED Global hacked… about 49,000 records of members and newsletter subscribers leaked (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210373))
- The company blocked the attacking IPs, removed the malware, replaced admin accounts and credentials and fixed the flaw. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210373))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
- Where we looked: Dailysecu report. The company's original apology was not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Limit where cloud server admin accounts and credentials are used, and detect new executables being installed.
- **Detection:** The malware sat for nine days before data left, so alert at once on large outbound transfers from servers.
- **Follow-on harm:** The data includes job titles and affiliations of overseas readers, so warn them by email about targeted phishing and impersonation.

## References

- Dailysecu (데일리시큐), Korea Economic Daily's English platform KED Global hacked… about 49,000 records of members and newsletter subscribers leaked (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210373

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
