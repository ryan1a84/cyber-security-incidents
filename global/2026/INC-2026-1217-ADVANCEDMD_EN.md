# [Incident Record] AdvancedMD (medical practice software, USA)

> Summary: EHR, e-prescribing and claims down; used by 65,000 practitioners. Platform shut after unauthorized activity, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-ADVANCEDMD |
| Target | AdvancedMD (medical practice software, USA) |
| Category | Overseas |
| Occurred | 12.17 detected |
| Disclosed | 12.17 |
| Type | Service outage |
| Damage | EHR, e-prescribing and claims down; used by 65,000 practitioners |
| Cause | Platform shut after unauthorized activity, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- AdvancedMD found unauthorized activity on its systems on December 17 and took its whole cloud platform offline. EHR, scheduling, e-prescribing, telehealth and claims stopped. [Reported]
- The service is used by more than 65,000 practitioners, 14,000 practices and 900 billing firms. It was still recovering on December 22, with e-prescribing and integrations left for later stages. [Reported]
- The company said it currently does not believe patient information was involved, but the investigation is not complete. [Reported]

## 2. Attack Techniques

- The company required every user to change passwords before regaining access. [Reported] ([SecurityWeek, Cyberattack Disrupts Healthcare Platform Used by 65,000 US Practitioners (2026.12)](https://www.securityweek.com/cyberattack-disrupts-healthcare-platform-used-by-65000-us-practitioners/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([SecurityWeek, Cyberattack Disrupts Healthcare Platform Used by 65,000 US Practitioners (2026.12)](https://www.securityweek.com/cyberattack-disrupts-healthcare-platform-used-by-65000-us-practitioners/))
- Where we looked: SecurityWeek, DysruptionHub.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Export an offline copy of schedules and medication lists every day for use when the medical SaaS is down.
- **Partner cutoff:** As integration partner Redox did, define in advance how to cut and reopen links to a breached vendor.

## References

- SecurityWeek, Cyberattack Disrupts Healthcare Platform Used by 65,000 US Practitioners (2026.12.22): https://www.securityweek.com/cyberattack-disrupts-healthcare-platform-used-by-65000-us-practitioners/
- DysruptionHub, AdvancedMD takes health care software offline over cybersecurity concern (2026.12.18): https://dysruptionhub.com/advancedmd-health-care-software-outage/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
