# [Incident Record] Washington Hotel (Japan)

> Summary: Unauthorized access to business data on servers, POS outages at some hotels. Ransomware; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0217-WASHINGTON-HOTEL |
| Target | Washington Hotel (Japan) |
| Category | Overseas |
| Occurred | 2.13 |
| Disclosed | 2.17 |
| Type | Ransomware |
| Damage | Unauthorized access to business data on servers, POS outages at some hotels |
| Cause | Ransomware; intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japanese business hotel chain Washington Hotel announced that a ransomware infection led to unauthorized access to business data on its servers [Official]. POS terminals at some hotels failed but there was no major business disruption, and it said member system data is on external servers [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The company discovered the intrusion on the night of February 13, set up a response headquarters the next day, and notified police and external security experts. [Official] ([TechRadar, Top Japanese hotel brand reveals cyberattack - Washington hotels hit by ransomware (2026.2)](https://www.techradar.com/pro/security/top-japanese-hotel-brand-reveals-cyberattack-washington-hotels-hit-by-ransomware))
- It said 'unauthorized access to various business data stored on servers was confirmed' and that whether data was leaked is under investigation. [Official] ([TechRadar, Top Japanese hotel brand reveals cyberattack - Washington hotels hit by ransomware (2026.2)](https://www.techradar.com/pro/security/top-japanese-hotel-brand-reveals-cyberattack-washington-hotels-hit-by-ransomware))
- Some hotels had POS terminal problems, and it said customer data for the member system 'Washington Net' is stored on off-site servers. No group has claimed responsibility. [Reported] ([TechRadar, Top Japanese hotel brand reveals cyberattack - Washington hotels hit by ransomware (2026.2)](https://www.techradar.com/pro/security/top-japanese-hotel-brand-reveals-cyberattack-washington-hotels-hit-by-ransomware))
- Where we looked: TechRadar (quoting the company notice). The original company notice could not be opened this time.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the hotel chain's head office–branch network and remote access equipment.
- **Business continuity:** Prepare offline operating procedures so POS and reservation terminals can run for a set period without the head office servers.

## References

- TechRadar, Top Japanese hotel brand reveals cyberattack - Washington hotels hit by ransomware (2026.2): https://www.techradar.com/pro/security/top-japanese-hotel-brand-reveals-cyberattack-washington-hotels-hit-by-ransomware

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
