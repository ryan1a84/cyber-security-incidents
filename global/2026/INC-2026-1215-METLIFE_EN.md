# [Incident Record] MetLife (insurance, USA)

> Summary: US group benefits portal data exposed (fields and count undisclosed). Unauthorized access to US group benefits portals, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1215-METLIFE |
| Target | MetLife (insurance, USA) |
| Category | Overseas |
| Occurred | 11.18 detected |
| Disclosed | 12.15 |
| Type | Data leak |
| Damage | US group benefits portal data exposed (fields and count undisclosed) |
| Cause | Unauthorized access to US group benefits portals, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- MetLife detected the intrusion on November 18 and disclosed it in an SEC filing on December 15. Data in its US group benefits portals was exposed. [Reported]
- Some systems were shut for less than a day and the portals have been restored. The company has not said what data or how many people were affected. [Reported]

## 2. Attack Techniques

- Members use the portals to manage health and dental benefits, personal details and payment information. The company said other systems were not disrupted. [Reported] ([SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12)](https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12)](https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/))
- Where we looked: SecurityWeek, TechCrunch.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep an up-to-date list of internet-facing portals so you can compare them as soon as the cause is published.
- **Portal query limits:** Set limits that detect and cut sessions pulling member records in bulk.

## References

- SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12.16): https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/
- TechCrunch, MetLife confirms data breach after November cyberattack (2026.12.15): https://techcrunch.com/2026/12/15/metlife-confirms-data-breach-after-november-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
