# [Incident Record] WellSky (home health and hospice software, USA)

> Summary: Home health and hospice records, scheduling, payroll checks down. Platforms shut after suspicious activity, cause undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-WELLSKY |
| Target | WellSky (home health and hospice software, USA) |
| Category | Overseas |
| Occurred | 12.17 |
| Disclosed | 12.18 |
| Type | Service outage |
| Damage | Home health and hospice records, scheduling, payroll checks down |
| Cause | Platforms shut after suspicious activity, cause undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- WellSky took its home health, hospice and personal care software down for emergency maintenance on the evening of December 17 and said the next day it had detected suspicious activity. [Reported]
- Its software is used at more than 20,000 client sites. Scheduling, visit records and payroll verification were blocked and still down on the morning of December 20. Any effect on patient data is undisclosed. [Reported]

## 2. Attack Techniques

- Users must reset passwords and enroll in MFA before returning. The company did not say whether account abuse was the cause. [Reported] ([DysruptionHub, WellSky takes home care platforms offline over cybersecurity concern (2026.12)](https://dysruptionhub.com/wellsky-home-care-cybersecurity-outage/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([DysruptionHub, WellSky takes home care platforms offline over cybersecurity concern (2026.12)](https://dysruptionhub.com/wellsky-home-care-cybersecurity-outage/))
- Where we looked: DysruptionHub.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Care agencies should keep offline copies of visit schedules and medication lists and a phone tree.
- **MFA by default:** Medical SaaS should require MFA on every account in normal times, not after an incident.

## References

- DysruptionHub, WellSky takes home care platforms offline over cybersecurity concern (2026.12.20): https://dysruptionhub.com/wellsky-home-care-cybersecurity-outage/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
