# [Incident Record] Rituals (Netherlands)

> Summary: Unauthorized download of member personal details, scale undisclosed. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0422-RITUALS |
| Target | Rituals (Netherlands) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.22 |
| Type | Data leak |
| Damage | Unauthorized download of member names, dates of birth and contact details |
| Cause | Unauthorized download of the member DB, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Cosmetics company Rituals confirmed an 'unauthorized download' of member data and notified customers in Europe, the UK and some in the US [Official]. It did not disclose how many of its 41 million members were affected.

## 2. Attack Techniques

- In April the company confirmed an 'unauthorized download' of member data and notified customers by email on April 22. [Official] ([TechCrunch, Cosmetics giant Rituals confirms data breach of customer membership records (2026.4.22)](https://techcrunch.com/2026/04/22/cosmetics-giant-rituals-confirms-data-breach-of-customer-membership-records/))
- Names, dates of birth, sex, addresses, emails, phone numbers, preferred stores and account types were included. [Official] ([TechCrunch, Cosmetics giant Rituals confirms data breach of customer membership records (2026.4.22)](https://techcrunch.com/2026/04/22/cosmetics-giant-rituals-confirms-data-breach-of-customer-membership-records/))
- The scale was withheld 'for security reasons', and the attack method and circumstances were not disclosed either. [Reported] ([TechCrunch, Cosmetics giant Rituals confirms data breach of customer membership records (2026.4.22)](https://techcrunch.com/2026/04/22/cosmetics-giant-rituals-confirms-data-breach-of-customer-membership-records/))
- The intrusion method and vulnerability type are undisclosed
- Where we looked: TechCrunch, Privacy Guides weekly roundup

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing accounts with bulk export rights on the member DB and external integrations.
- **Exfiltration detection:** Put approvals and alerts on bulk downloads of member data.

## References

- TechCrunch, Cosmetics giant Rituals confirms data breach of customer membership records (2026.4.22): https://techcrunch.com/2026/04/22/cosmetics-giant-rituals-confirms-data-breach-of-customer-membership-records/
- Privacy Guides, Data Breach Roundup (Apr 17 - 23, 2026) (2026.4.24): https://www.privacyguides.org/news/2026/04/24/data-breach-roundup-apr-17-23-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
