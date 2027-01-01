# [Incident Record] LMU Munich student registration system (Germany)

> Summary: Basic student registration data judged to have been exfiltrated through unauthorized access. Includes bank account and health insurance numbers; number of people and path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0919-LMU-MUNICH |
| Target | LMU Munich student registration system (Germany) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 9.19 |
| Type | Data leak |
| Damage | Presumed leak of student registration data (bank accounts, health insurance numbers, etc.) |
| Cause | Attack on IT systems, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Ludwig Maximilian University of Munich (LMU) announced unauthorized access to student registration data on September 19 [Official]. The affected server was taken off the network, registration work was briefly halted, and the Bavarian State Criminal Police Office is investigating [Official].

## 2. Attack Techniques

- An unauthorized actor accessed basic student registration data, and the university said it believes the data was exfiltrated. [Official] ([LMU München, Information about a personal data breach (2026.9)](https://www.lmu.de/en/newsroom/news-overview/news/information-about-a-personal-data-breach-f446c16e.html))
- Affected items are name, date of birth, address, contact details, bank account information such as IBAN, health insurance number, student aid (BAföG) number, educational background, and some reasons for leave of absence (GDPR Article 9 sensitive data). [Official] ([LMU München, Information about a personal data breach (2026.9)](https://www.lmu.de/en/newsroom/news-overview/news/information-about-a-personal-data-breach-f446c16e.html))
- The notice does not give the number of affected people; one roundup puts it at about 600,000 records. [Reported] ([GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10)](https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: LMU notice, GRC Solutions September roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** For academic registration servers that collect bank account and health insurance numbers, first check externally exposed points and admin accounts.
- **Separate sensitive data:** Separate sensitive data such as reasons for leave of absence from the basic registration DB and control access to it separately.

## References

- LMU München, Information about a personal data breach (2026.9.19): https://www.lmu.de/en/newsroom/news-overview/news/information-about-a-personal-data-breach-f446c16e.html
- GRC Solutions, Global data breaches and cyber attacks in September 2026 (2026.10): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-september-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
