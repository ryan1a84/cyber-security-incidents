# [Incident Record] Monroe University (USA)

> Summary: About 320,000 people; SSNs, passport numbers and medical information leaked. Intrusion in December 2024, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0102-MONROE-UNIV |
| Target | Monroe University (USA) |
| Category | Overseas |
| Occurred | 2024.12.23 |
| Disclosed | 1.2 |
| Type | Data leak |
| Damage | SSNs, passports and medical information of about 320,000 people leaked |
| Cause | External intrusion, intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Monroe University in New York, USA, sent notification letters on January 2 stating that a system intrusion in December 2024 exposed personal data of about 320,000 people [Official]. It did not disclose the intrusion path, and a class action was filed after the notice [Reported].

## 2. Attack Techniques

- The intrusion occurred on December 23, 2024, and files containing sensitive data were only identified on September 30, 2025. [Official] ([Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2)](https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026))
- Notification letters were sent on January 2, 2026, to about 320,000 people. [Official] ([Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2)](https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026))
- Leaked items included names, dates of birth, SSNs, driver's licenses, passport numbers, medical and health insurance information, account credentials, financial account information and student information. [Reported] ([Privacy Guides, Data Breach Roundup (Jan 9 – Jan 15, 2026) (2026.1)](https://www.privacyguides.org/news/2026/01/16/data-breach-roundup-jan-9-jan-15-2026/))
- A lawsuit was filed against the university after the notice. [Reported] ([Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2)](https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026))
- The intrusion method and vulnerability type are undisclosed. Where we looked: Security Magazine January roundup, Privacy Guides weekly roundup (citing BleepingComputer).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths and admin accounts that reach academic and finance systems.
- **Detection delay:** It took 9 months from the intrusion (2024.12) to identifying the data (2025.9), so continuously analyze bulk access logs on file servers.

## References

- Security Magazine, 7 data breaches, exposures to know about: January 2026 (2026.2): https://www.securitymagazine.com/articles/102110-7-data-breaches-exposures-to-know-about-january-2026
- Privacy Guides, Data Breach Roundup (Jan 9 – Jan 15, 2026) (2026.1): https://www.privacyguides.org/news/2026/01/16/data-breach-roundup-jan-9-jan-15-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
