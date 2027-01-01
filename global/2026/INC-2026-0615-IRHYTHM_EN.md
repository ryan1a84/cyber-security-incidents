# [Incident Record] iRhythm Technologies (US)

> Summary: About 8.18 million people (names, dates of birth, insurance numbers, etc.). Leaked from a third-party-hosted business app, accessed through social engineering.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0615-IRHYTHM |
| Target | iRhythm Technologies (US) |
| Category | Overseas |
| Occurred | 6.3–6.8 |
| Disclosed | 6.15 |
| Type | Data leak |
| Damage | About 8.18 million people (names, dates of birth, insurance numbers, etc.) |
| Cause | Leaked from a third-party-hosted business app, accessed through social engineering |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- ECG patch maker iRhythm first disclosed the incident in an SEC filing on June 15, and an October HHS filing raised the number affected to 8,179,772 [Reported].
- The attacker demanded money in exchange for not releasing the data [Official].

## 2. Attack Techniques

- Between June 3 and 8, information was downloaded from some business apps hosted by a third party, and abnormal activity was detected on June 8. [Reported] ([CyberInsider, iRhythm's June data breach has impacted over 8.18 million people (2026.10)](https://cyberinsider.com/irhythm-data-breach-8-million-people/))
- The company said the attacker obtained the information through social engineering but did not disclose the app vendor or the method. [Official] ([CyberInsider, iRhythm's June data breach has impacted over 8.18 million people (2026.10)](https://cyberinsider.com/irhythm-data-breach-8-million-people/))
- On June 9, the attacker made contact and demanded money in exchange for not releasing the data. [Official] ([CyberInsider, iRhythm's June data breach has impacted over 8.18 million people (2026.10)](https://cyberinsider.com/irhythm-data-breach-8-million-people/))
- The leaked items are name, address, date of birth, contact details, insurance number, date of service, and account and device serial numbers. [Reported] ([SecurityWeek, HHS Filing Puts iRhythm Data Breach Toll at 8.2 Million (2026.10)](https://www.securityweek.com/hhs-filing-puts-irhythm-data-breach-toll-at-8-2-million/))

## 3. Prevention Checkpoints

- **SaaS accounts:** Put phishing-resistant MFA on externally hosted business app accounts and strengthen helpdesk identity verification. (based on inferred path)
- **Bulk downloads:** Detect and alert on bulk exports and API downloads from SaaS apps.

## References

- CyberInsider, iRhythm's June data breach has impacted over 8.18 million people (2026.10.29): https://cyberinsider.com/irhythm-data-breach-8-million-people/
- SecurityWeek, HHS Filing Puts iRhythm Data Breach Toll at 8.2 Million (2026.10.29): https://www.securityweek.com/hhs-filing-puts-irhythm-data-breach-toll-at-8-2-million/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
