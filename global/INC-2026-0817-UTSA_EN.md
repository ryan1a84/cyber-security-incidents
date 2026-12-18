# [Incident Record] University of Texas at San Antonio UTSA (US)

> Summary: Threat activity detected at the network perimeter just before the start of the semester. Some systems taken down and all passwords reset.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0817-UTSA |
| Target | University of Texas at San Antonio UTSA (US) |
| Category | Overseas |
| Occurred | 8.15~8.16 |
| Disclosed | 8.17 |
| Type | Service outage |
| Damage | Some systems including phones halted; passwords of about 40,000 students reset |
| Cause | Threat activity at the network perimeter; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- UTSA announced on Monday (8.17) that it found threat activity on its academic campus over the weekend [Official].
- Course registration and payment systems were expected to be affected across six campuses attended by about 40,000 students, and payment deadlines were extended [Reported].
- No group has claimed the attack [Reported].

## 2. Attack Techniques

- The university said the threat activity was detected at the university network perimeter and stopped before reaching core systems. [Official] ([The Record, Some UTSA systems shut down by cyberattack (2026.8)](https://therecord.media/university-of-texas-forced-to-take-systems-offline-cyberattack-san-antonio))
- Some systems including phones were taken down, and passwords of all students and staff were reset. [Official] ([The Record, Some UTSA systems shut down by cyberattack (2026.8)](https://therecord.media/university-of-texas-forced-to-take-systems-offline-cyberattack-san-antonio))
- The CTO said there was no evidence of data access or exfiltration. [Official] ([The Record, Some UTSA systems shut down by cyberattack (2026.8)](https://therecord.media/university-of-texas-forced-to-take-systems-offline-cyberattack-san-antonio))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: The Record (citing university notice), cm-alliance August roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking university perimeter devices (VPN, SSO portal) and mass login attempts against accounts.
- **Limiting damage:** For busy periods such as the start of semester and registration, prepare bulk password reset procedures and extra help desk staff in advance.

## References

- The Record, University of Texas forced to take systems offline after cyberattack in San Antonio (2026.8.18): https://therecord.media/university-of-texas-forced-to-take-systems-offline-cyberattack-san-antonio

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
