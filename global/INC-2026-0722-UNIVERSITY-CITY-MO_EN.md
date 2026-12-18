# [Incident Record] University City (Missouri, USA)

> Summary: An outage that a St. Louis suburb had called a "server problem" was confirmed as a cyberattack. Utility payments, card payments and building permits disrupted for over a month.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0722-UNIVERSITY-CITY-MO |
| Target | University City (Missouri, USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.22 |
| Type | Service disruption |
| Damage | Prolonged outage of online administration including utility payments, card payments and building permits |
| Cause | Attack on the city network; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- University City, Missouri confirmed on Wednesday, July 22 that an outage it had for weeks called a "server problem" was a cyberattack [Official].
- Utility payments, all card payments (parking violations, trash collection, etc.) and building permits were handled manually, with no schedule for full recovery. Public safety operations were not affected.

## 2. Attack Techniques

- The city said its network was attacked with "malicious intent," cutting network connectivity and blocking access to several core systems and online services. [Official] ([GovTech, Cyber attack behind monthlong outage in St. Louis suburb (2026.07)](https://www.govtech.com/security/cyber-attack-behind-monthlong-outage-in-st-louis-suburb))
- It said malicious activity was stopped before personal information was exfiltrated and that there was no evidence of access to personal information. [Official] ([GovTech, Cyber attack behind monthlong outage in St. Louis suburb (2026.07)](https://www.govtech.com/security/cyber-attack-behind-monthlong-outage-in-st-louis-suburb))
- City notices have been posted since June 17, and residents say they had experienced online payment outages since spring. [Reported] ([GovTech, Cyber attack behind monthlong outage in St. Louis suburb (2026.07)](https://www.govtech.com/security/cyber-attack-behind-monthlong-outage-in-st-louis-suburb))
- Where we looked: GovTech (St. Louis Post-Dispatch), BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the patch status of externally exposed servers and remote access accounts.
- **Notices:** If an outage may be caused by an attack, warn residents about impersonation and payment scams first, even before confirmation.

## References

- GovTech, Cyber attack behind monthlong outage in St. Louis suburb (2026.7.23): https://www.govtech.com/security/cyber-attack-behind-monthlong-outage-in-st-louis-suburb
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
