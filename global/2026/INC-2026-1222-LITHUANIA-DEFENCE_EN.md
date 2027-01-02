# [Incident Record] Lithuanian Ministry of Defence and military (email servers, part of 16 cases, Lithuania)

> Summary: Work email and unclassified documents accessed; 16 bodies hit, many public. Microsoft .NET flaw NemesIIS exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-LITHUANIA-DEFENCE |
| Target | Lithuanian Ministry of Defence and military (email servers, part of 16 cases, Lithuania) |
| Category | Overseas |
| Occurred | Mid-December |
| Disclosed | 12.22 |
| Type | Vulnerability exploitation |
| Damage | Work email and unclassified documents accessed; 16 bodies hit, many public |
| Cause | Microsoft .NET flaw NemesIIS exploited |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- Mid-December: Public email servers of the ministry and military were breached. Staff work email was accessed. [Reported]
- 12.22: The defence minister confirmed it and said no classified data leaked. [Reported]
- The same flaw hit 16 bodies. The Centro Poliklinika clinic in Vilnius and the cultural heritage department were among the worst. [Reported]
- Sources differ on the number of public bodies, 9 or 11. [Reported]

## 2. Attack Techniques

- The National Cyber Security Centre tied the cases to CVE-2026-142748 (NemesIIS). [Reported] ([UNITED24 Media, Hackers Breach Lithuania's Defense Ministry Email Servers (2026.12.22)](https://united24media.com/world/hackers-breach-lithuanias-defense-ministry-and-military-email-servers-in-broad-cyberattack-25474))
- On the defence side, a mobile phone management platform was also involved. [Reported] ([Bernama, Cyber Incidents Linked To Microsoft Vulnerability Hit Lithuanian Defence Servers (2026.12.23)](https://www.bernama.com/en/world/news.php?id=2651380))
- Where we looked: UNITED24 Media, Bernama. The LRT story did not open.

## 3. Prevention Checkpoints

- **NemesIIS patch:** Apply the 12.8 .NET update and reboot. If late, hunt for web shells.
- **Mail servers:** Move internet-facing webmail behind a VPN.

## References

- UNITED24 Media, Hackers Breach Lithuania's Defense Ministry Email Servers (2026.12.22): https://united24media.com/world/hackers-breach-lithuanias-defense-ministry-and-military-email-servers-in-broad-cyberattack-25474
- Bernama, Cyber Incidents Linked To Microsoft Vulnerability Hit Lithuanian Defence Servers (2026.12.23): https://www.bernama.com/en/world/news.php?id=2651380

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
