# [Incident Record] NRG Energy (power and energy, US)

> Summary: Names, addresses and dates of birth of customers and prospective customers (number undisclosed). Unauthorized access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-NRG-ENERGY |
| Target | NRG Energy (power and energy, US) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.4 |
| Type | Data leak |
| Damage | Names, addresses and dates of birth of customers and prospective customers (number undisclosed) |
| Cause | Unauthorized access, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- NRG Energy, a power company with about 8 million customers in North America, disclosed theft of customer data in an SEC filing [Official].
- Generation facilities and customer service were not affected, and the company said it does not expect a material impact [Official].

## 2. Attack Techniques

- In an SEC filing on December 4, the company said names, addresses and dates of birth of some customers and prospective customers may have been leaked, and that there was no evidence of leaks of sensitive data such as financial information. [Official] ([SecurityWeek, US Power Giant NRG Reveals Customer Data Theft (2026.12)](https://www.securityweek.com/us-power-giant-nrg-reveals-customer-data-theft/))
- On November 30, a few days before the filing, LockBit listed subsidiary Direct Energy on its leak site, but the filing did not mention ransomware or Direct Energy, so a link between the two has not been confirmed. [Reported] ([SecurityWeek, US Power Giant NRG Reveals Customer Data Theft (2026.12)](https://www.securityweek.com/us-power-giant-nrg-reveals-customer-data-theft/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: SecurityWeek (citing the SEC filing), Privacy Guides weekly roundup. [Reported] ([SecurityWeek, US Power Giant NRG Reveals Customer Data Theft (2026.12)](https://www.securityweek.com/us-power-giant-nrg-reveals-customer-data-theft/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check external paths that reach the customer DB together with access permissions of subsidiary systems.
- **Subsidiary leak claims:** Have a procedure to immediately confirm, at the group level, whether a breach occurred when a subsidiary's name appears on a leak site.

## References

- SecurityWeek, US Power Giant NRG Reveals Customer Data Theft (2026.12.7): https://www.securityweek.com/us-power-giant-nrg-reveals-customer-data-theft/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
