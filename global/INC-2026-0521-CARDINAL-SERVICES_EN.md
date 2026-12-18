# [Incident Record] Cardinal Services (HR and payroll services firm, US)

> Summary: Leak notices to 142,323 people after two breaches. Two ransomware groups each made claims; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0521-CARDINAL-SERVICES |
| Target | Cardinal Services (HR and payroll services firm, US) |
| Category | Overseas |
| Occurred | 2025.6.30 (2nd 2025.8.8) |
| Disclosed | 5.21 |
| Type | Data leak |
| Damage | Personal data of 142,323 people, two breaches |
| Cause | Two rounds of unauthorized access, claimed by two ransomware groups |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Oregon HR and payroll services firm Cardinal Services sent leak notices to 142,323 people around May 21 after two breaches [Official]. The firm handles payroll and HR data for client companies' employees [Reported].

## 2. Attack Techniques

- The company said it learned of unauthorized access around June 30, 2025, and found additional unauthorized access on August 8 while investigating. [Official] ([Comparitech, Oregon employment firm notifies 142,000 people of two data breaches claimed by ransomware gangs (2026.05)](https://www.comparitech.com/news/oregon-employment-firm-notifies-142000-people-of-two-data-breaches-claimed-by-ransomware-gangs/))
- The leaked items in the notice are redacted, but since identity theft monitoring was offered, Social Security numbers may have been included. [Inferred] ([Comparitech, Oregon employment firm notifies 142,000 people of two data breaches claimed by ransomware gangs (2026.05)](https://www.comparitech.com/news/oregon-employment-firm-notifies-142000-people-of-two-data-breaches-claimed-by-ransomware-gangs/))
- Rhysida claimed the first attack and INC claimed the second (140GB); the company confirmed neither claim. [Claimed] ([Comparitech, Oregon employment firm notifies 142,000 people of two data breaches claimed by ransomware gangs (2026.05)](https://www.comparitech.com/news/oregon-employment-firm-notifies-142000-people-of-two-data-breaches-claimed-by-ransomware-gangs/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Comparitech (citing the notice filed with the Maine Attorney General), CM Alliance May roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing remote access devices and admin accounts.
- **Re-intrusion:** The attacker got back in after the first response. After a compromise, change all accounts and keys and sweep again for remaining footholds.

## References

- Comparitech, Oregon employment firm notifies 142,000 people of two data breaches claimed by ransomware gangs (2026.05.21): https://www.comparitech.com/news/oregon-employment-firm-notifies-142000-people-of-two-data-breaches-claimed-by-ransomware-gangs/
- CM Alliance, Biggest Cyber Attacks, Data Breaches & Ransomware Attacks of May 2026 (2026.06): https://cm-alliance.com/cybersecurity-blog/biggest-cyber-attacks-data-breaches-ransomware-attacks-of-may-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
