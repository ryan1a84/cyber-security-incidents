# [Incident Record] Sh Suhyup Bank (Sh수협은행) (website personal information lookup service)

> Summary: Names, addresses, contact details, emails, etc. of 54 customers. Real-name numbers the attacker held were brute-forced into the personal information lookup service.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-SUHYUP-BANK |
| Target | Sh Suhyup Bank (website personal information lookup service) |
| Category | Domestic |
| Occurred | 11.25 |
| Disclosed | 11.26 |
| Type | Brute force lookup |
| Damage | Names, addresses, contact details, emails, etc. of 54 customers |
| Cause | Real-name numbers the attacker held were brute-forced into the personal information lookup service |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.25: For 9 hours 50 minutes, from 6:40 p.m. to 4:30 a.m. on the 26th, a hacker entered real-name numbers into the website's personal information lookup/management service. [Reported]
- 11.26: The bank became aware of the incident at 2:30 a.m. and reported the leak of 54 customers' data to the Financial Supervisory Service (FSS) that afternoon. [Reported]
- 11.27: The leaked items were reported as name, address, postal code, home and mobile phone numbers and email (MTN); another report said loan information, credit information and addresses were included (iNews24). [Reported]

## 2. Attack Techniques

- The hacker randomly entered real-name numbers in their possession into the website's personal information lookup/management service to view customer data. [Reported] ([MTN, Sh Suhyup Bank also hacked… names, addresses and contact details of 54 customers leaked (2026.11.27)](https://news.mtn.co.kr/article/2026112716120592389))
- The attack lasted 9 hours 50 minutes, and the bank became aware at 2:30 a.m. on the 26th, about 8 hours after it began. [Reported] ([MTN, Sh Suhyup Bank also hacked… names, addresses and contact details of 54 customers leaked (2026.11.27)](https://news.mtn.co.kr/article/2026112716120592389))
- The bank said the incident analysis team of its cyber security operations center was identifying the path and cause based on access records. [Reported] ([iNews24 (아이뉴스24), Sh Suhyup Bank also breached⋯loan and credit data of 54 customers leaked (2026.11.27)](https://inews24.com/view/2031098))

## 3. Prevention Checkpoints

- **Sh Suhyup Bank website personal information lookup service:** Add identity verification so that lookups are not possible with a real-name number alone, and block consecutive real-name number entries from the same source with rate limits.
- **Security monitoring:** Set real-time detection rules for patterns where different real-name numbers are queried in succession from one IP/session, to cut the roughly 8 hours it took to become aware.
- **Lookup screen:** Mask response items such as address, contact details and email to reduce what is disclosed even when a lookup succeeds.

## References

- MTN, Sh Suhyup Bank also hacked… names, addresses and contact details of 54 customers leaked (2026.11.27): https://news.mtn.co.kr/article/2026112716120592389
- iNews24, Sh Suhyup Bank also breached⋯loan and credit data of 54 customers leaked (2026.11.27): https://inews24.com/view/2031098

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
