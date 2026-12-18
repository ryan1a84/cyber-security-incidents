# [Incident Record] Changi Airport Group (Singapore)

> Summary: Booking and passport information of about 1.7 million passengers. Unauthorized access to an operations support cloud system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-CHANGI-AIRPORT |
| Target | Changi Airport Group (Singapore) |
| Category | Overseas |
| Occurred | Detected 12.6 |
| Disclosed | 12.10 |
| Type | Data leak |
| Damage | Booking and passport information of about 1.7 million passengers |
| Cause | Unauthorized access to an operations support cloud system, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Singapore's Changi Airport Group said on December 10 that booking and passport information of about 1.7 million passengers had been stolen [Official].
- Flights operated normally, and the Personal Data Protection Commission (PDPC) opened an investigation [Reported].

## 2. Attack Techniques

- On December 6, unauthorized access was detected in a cloud-based system supporting airport operations, and it was disclosed four days later. [Reported] ([Nation Thailand, Changi hack detected on Dec 6 exposed 1.7m passengers' data (2026.12)](https://www.nationthailand.com/news/world/40074508))
- Personal data related to flight bookings and passport information were leaked; card and bank account information was not included. [Official] ([SecurityWeek, In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban (2026.12)](https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/))
- The affected system was isolated and outside experts were called in. The Civil Aviation Authority of Singapore (CAAS) directed the aviation industry to strengthen system monitoring. [Reported] ([Nation Thailand, Changi hack detected on Dec 6 exposed 1.7m passengers' data (2026.12)](https://www.nationthailand.com/news/world/40074508))
- The intrusion method and vulnerability type are undisclosed, and the group said it was unrelated to the Amadeus outage in Japan around the same time. Where we looked: Changi Airport notice page (body not displayed), Nation Thailand, SecurityWeek. [Reported] ([Nation Thailand, Changi hack detected on Dec 6 exposed 1.7m passengers' data (2026.12)](https://www.nationthailand.com/news/world/40074508))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking access accounts, API keys and external exposure settings of cloud systems holding passport information.
- **Passport information:** Keep a short retention period for passport information in booking-linked systems and detect bulk lookups.

## References

- SecurityWeek, In Other News: Cyber Command Hack, Celebrity Passports Exposed, Chinese Car Ban (2026.12.11): https://www.securityweek.com/in-other-news-cyber-command-hack-celebrity-passports-exposed-chinese-car-ban/
- Nation Thailand, Changi hack detected on Dec 6 exposed 1.7m passengers' data (2026.12.11): https://www.nationthailand.com/news/world/40074508

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
