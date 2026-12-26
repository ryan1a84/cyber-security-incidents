# [Incident Record] Vimo (GetInsured, state health insurance exchange platform, USA)

> Summary: Nine state exchanges down; data of 100,000+ in two states accessed. Unauthorized access at platform vendor, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-VIMO-GETINSURED |
| Target | Vimo (GetInsured, state health insurance exchange platform, USA) |
| Category | Overseas |
| Occurred | 12.10 |
| Disclosed | 12.10 |
| Type | Data leak |
| Damage | Nine state exchanges down; data of 100,000+ in two states accessed |
| Cause | Unauthorized access at platform vendor, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- A cyber incident around December 10 at Vimo, which runs state health insurance exchanges, took down enrollment sites in nine states: Pennsylvania, Georgia, Nevada, Virginia, Oregon, Illinois, Minnesota, New Jersey and New Mexico. All have been restored. [Reported]
- Illinois said on December 16 that data of 63,126 customers was accessed, and Nevada said on December 17 about 41,000. Illinois had said on December 11 that no personal data was affected. [Reported]
- Vimo said the other seven states appear unaffected but it is still checking. Both states extended enrollment deadlines. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Becker's Hospital Review, Illinois, Nevada hit with data breach during multistate ACA exchange outage (2026.12)](https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/illinois-hit-with-data-breach-during-multistate-aca-exchange-outage/))
- Where we looked: Becker's Hospital Review.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Because one vendor holds data for many states, verify that databases and access rights are separated by state.
- **Avoid early denials:** Say an investigation is under way rather than announcing no impact before log review is finished.

## References

- Becker's Hospital Review, Illinois, Nevada hit with data breach during multistate ACA exchange outage (2026.12.18): https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/illinois-hit-with-data-breach-during-multistate-aca-exchange-outage/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
