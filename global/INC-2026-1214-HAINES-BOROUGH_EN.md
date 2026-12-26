# [Incident Record] Haines Borough (Alaska, USA)

> Summary: Email server isolated and rebuilt, public comments lost. Attack on critical flaw in Microsoft IIS.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-HAINES-BOROUGH |
| Target | Haines Borough (Alaska, USA) |
| Category | Overseas |
| Occurred | 12.13 |
| Disclosed | 12.14 |
| Type | Service outage |
| Damage | Email server isolated and rebuilt, public comments lost |
| Cause | Attack on critical flaw in Microsoft IIS |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Haines Borough, Alaska, saw a "hit" on its Microsoft server on the night of December 13, quarantined it at once and lost staff email into the next day. [Reported]
- A contractor rebuilt the server overnight. Public comments emailed over the weekend could not be recovered and residents were asked to resend them. The IT technician did not believe the borough had been breached and knew of no sensitive data leak. [Reported]

## 2. Attack Techniques

- The technician tied it to a critical flaw in Microsoft IIS that is affecting organizations worldwide. [Reported] ([Chilkat Valley News, Borough emails down due to cybersecurity incident (2026.12)](https://www.chilkatvalleynews.com/2026/12/14/borough-emails-down-due-to-cybersecurity-incident/))
- Where we looked: Chilkat Valley News.

## 3. Prevention Checkpoints

- **Reduce mail server exposure:** Small municipalities should move self-run mail servers to cloud mail or put web access behind VPN.
- **Back up mail:** Back up mail daily to separate storage so recent messages survive a rebuild.

## References

- Chilkat Valley News, Borough emails down due to cybersecurity incident (2026.12.14): https://www.chilkatvalleynews.com/2026/12/14/borough-emails-down-due-to-cybersecurity-incident/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
