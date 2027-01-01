# [Incident Record] GHD Digital (i:Create calendar platform for municipal websites, Canada)

> Summary: Names, emails, hashed passwords of municipal calendar users. Application flaw in legacy calendar platform exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-GHD-DIGITAL-ICREATE |
| Target | GHD Digital (i:Create calendar platform for municipal websites, Canada) |
| Category | Overseas |
| Occurred | 11.3 detected |
| Disclosed | 12.09 |
| Type | Data leak |
| Damage | Names, emails, hashed passwords of municipal calendar users |
| Cause | Application flaw in legacy calendar platform exploited |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- GHD Digital found unauthorized activity on November 3 on servers for i:Create, a legacy calendar platform used on municipal websites, and told client municipalities on November 13. [Official]
- Durham Region, Ontario, said names, emails, event registrations and some hashed passwords may be exposed; card numbers were not stored. The Region of Waterloo told subscribers on December 14 that names and emails may be exposed. [Official]
- The Township of Langley, British Columbia, also told 364 subscribers on December 18 about unauthorized activity on November 3 on the calendar platform of its former website provider. The matching date and platform suggest the same incident. [Inferred]

## 2. Attack Techniques

- An outsider exploited an application vulnerability, got into the i:Create servers and reached the calendar databases. [Official] ([Durham Region, Former i:Create Calendar incident (2026.12)](https://www.durham.ca/regional-government/departments/corporate-services/icreate/))
- GHD Digital says the vulnerability has been removed, and the legacy system will be retired by year end. [Reported] ([CBC News(Yahoo News Canada), Usernames and email addresses may have been exposed in data breach, Region of Waterloo warns (2026.12)](https://ca.news.yahoo.com/usernames-email-addresses-may-exposed-184435924.html))
- Where we looked: Durham Region, CBC News(Yahoo News Canada), Aldergrove Star.

## 3. Prevention Checkpoints

- **Retire legacy platforms:** Shut down leftover calendar and form servers and delete their data as soon as the new website goes live.
- **Vendor notice deadline:** Municipal contracts should require vendors to report a breach within 72 hours, not ten days later.

## References

- Durham Region, Former i:Create Calendar incident (2026.12.9): https://www.durham.ca/regional-government/departments/corporate-services/icreate/
- CBC News(Yahoo News Canada), Usernames and email addresses may have been exposed in data breach, Region of Waterloo warns (2026.12.14): https://ca.news.yahoo.com/usernames-email-addresses-may-exposed-184435924.html
- Aldergrove Star, 364 affected by 'cybersecurity' incident on Township website (2026.12.22): https://aldergrovestar.com/2026/12/22/364-affected-by-cybersecurity-incident-on-township-website/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
