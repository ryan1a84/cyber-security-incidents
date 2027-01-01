# [Incident Record] PointClickCare (senior care EHR, Canada)

> Summary: Resident records and medication tools down in US and Canada. Platform shut after suspicious activity, cause undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-POINTCLICKCARE |
| Target | PointClickCare (senior care EHR, Canada) |
| Category | Overseas |
| Occurred | 12.25 |
| Disclosed | 12.25 |
| Type | Service outage |
| Damage | Resident records and medication tools down in US and Canada |
| Cause | Platform shut after suspicious activity, cause undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- PointClickCare detected suspicious activity on December 25 and took its senior care EHR platform offline as a precaution. The outage began at 5 a.m. Eastern. [Reported]
- Medication records, pharmacy links and sign-in stopped in the US and Canada, and the backup medication record service was also unavailable. The company says 27,000 senior care facilities use its network. [Reported]
- Unauthorized access and patient data theft have not been confirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([DysruptionHub, PointClickCare takes senior care platform offline over cyber concerns (2026.12)](https://dysruptionhub.com/pointclickcare-senior-care-records-outage/))
- Where we looked: DysruptionHub.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep a separate on-site copy of medication records, since the vendor's backup service can fail at the same time.
- **Isolate backup service:** Vendors should run the backup medication service on separate authentication and infrastructure.

## References

- DysruptionHub, PointClickCare takes senior care platform offline over cyber concerns (2026.12.25): https://dysruptionhub.com/pointclickcare-senior-care-records-outage/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
