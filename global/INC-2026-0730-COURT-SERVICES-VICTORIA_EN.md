# [Incident Record] Court Services Victoria (Australia)

> Summary: Online hearing connection information for the Magistrates' and Children's Courts leaked. Participants' emails and roles; hacker "2019" published 28,000 lines.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0730-COURT-SERVICES-VICTORIA |
| Target | Court Services Victoria (Australia) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.30 |
| Type | Data leak |
| Damage | Emails and roles of online hearing participants leaked |
| Cause | Unauthorized access to the online hearing connection system, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Court Services Victoria (CSV) in Australia confirmed it is responding to a data security incident involving the Magistrates' Court and Children's Court [Official].
- Hacker "2019" posted on a forum on July 15 claiming to hold more than 28,600 lines of court records, and released part of it for free [Claimed].

## 2. Attack Techniques

- What leaked is information used to connect participants to online hearings of regional courts from 2022 to 2026. [Official] ([Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.07)](https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims))
- Beyond public information (case names, hearing dates and times, participant names), email addresses and roles in the case (lawyer, staff, observer, etc.) leaked. [Official] ([Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.07)](https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims))
- The system is separate from the case management system (CMS), and CSV only said it "has closed the path used to access the information." [Official] ([Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.07)](https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims))
- Hacker "2019" was reported to have targeted several Australian organizations this year. [Claimed] ([Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.07)](https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims))
- Where we looked: Cyber Daily, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Apply the same access controls as the main system to auxiliary systems that handle hearing schedules and connection information.
- **Data retention:** Delete data whose use has ended, such as connection information for past hearings, after a set period.

## References

- Cyber Daily, Court Services Victoria courts data breach following hacker claims (2026.7.30): https://www.cyberdaily.au/security/13979-exclusive-court-services-victoria-courts-data-breach-following-hacker-claims
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
