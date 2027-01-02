# [Incident Record] ACNC charities regulator (Charity Portal, via a third-party provider, Australia)

> Summary: Names and emails in 352 portal records accessed. Login data accessed through a third-party provider.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-ACNC |
| Target | ACNC charities regulator (Charity Portal, via a third-party provider, Australia) |
| Category | Overseas |
| Occurred | 12.2–12.5 |
| Disclosed | 12.14 |
| Type | Supply chain |
| Damage | Names and emails in 352 portal records accessed |
| Cause | Login data accessed through a third-party provider |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- Names and emails for 352 records logged in on 12.2–12.5 were accessed. No evidence of copying or changes, it said. [Reported]
- 12.14: It was disclosed. Those affected were told and the privacy regulator notified. [Reported]

## 2. Attack Techniques

- The provider and the method are undisclosed. [Reported] ([SmartCompany, Cybersecurity incidents and breaches live update (2026.12.15)](https://smartcompany.com.au/information-technology/live-update-cybersecurity-incidents-and-breaches-december-15))
- Where we looked: SmartCompany, IronSights.

## 3. Prevention Checkpoints

- **Outsourced login:** Cut the fields and retention of user logs kept by the login provider.
- **Charities:** Warn charities about fake registration renewal emails.

## References

- SmartCompany, Cybersecurity incidents and breaches live update (2026.12.15): https://smartcompany.com.au/information-technology/live-update-cybersecurity-incidents-and-breaches-december-15
- IronSights, Australian Data Breaches 2026 (2026.12.31): https://ironsights.com.au/australian-data-breach-tracker/2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
