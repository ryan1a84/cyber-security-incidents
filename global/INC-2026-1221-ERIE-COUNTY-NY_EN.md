# [Incident Record] Erie County (New York, USA)

> Summary: About 20 servers and accounting system breached; 5,000 passwords reset. AI bot entered network through internet phone lines.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-ERIE-COUNTY-NY |
| Target | Erie County (New York, USA) |
| Category | Overseas |
| Occurred | 12.19 |
| Disclosed | 12.21 |
| Type | Unauthorized access |
| Damage | About 20 servers and accounting system breached; 5,000 passwords reset |
| Cause | AI bot entered network through internet phone lines |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Erie County, New York, said on December 21 that an AI bot got into its network through internet-based phone lines early on Saturday, December 19. [Reported]
- About 20 of 300 servers were affected and the accounting and management software used by nearly every department was accessed. Whether data was removed is under review. [Reported]
- The breach was stopped before a takeover or ransom demand. Systems were restored from Friday's backup by Monday morning, and all 5,000 employees got new passwords. [Reported]

## 2. Attack Techniques

- The attacker came in through phone system connections, hit a Clerk's Office server first, then reached the accounting software. The county has since patched the phone system. [Reported] ([GovTech, AI Bot Infiltrates Internet Phone Lines in Erie County, N.Y. (2026.12)](https://www.govtech.com/security/ai-bot-infiltrates-internet-phone-lines-in-erie-county-n-y))
- The phone product and the flaw exploited were not disclosed. [Reported] ([GovTech, AI Bot Infiltrates Internet Phone Lines in Erie County, N.Y. (2026.12)](https://www.govtech.com/security/ai-bot-infiltrates-internet-phone-lines-in-erie-county-n-y))
- Where we looked: GovTech.

## 3. Prevention Checkpoints

- **Isolate IP phones:** Put IP phone servers in a separate segment and block access from the phone network to servers.
- **Patch phone systems:** Patch internet-facing communications gear on the same deadline as servers.
- **Daily backups:** Back up daily and test restores so you can roll back to the previous day, as happened here.

## References

- GovTech, AI Bot Infiltrates Internet Phone Lines in Erie County, N.Y. (2026.12.22): https://www.govtech.com/security/ai-bot-infiltrates-internet-phone-lines-in-erie-county-n-y

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
