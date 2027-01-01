# [Incident Record] US Department of Justice (emergency communications system, USA)

> Summary: Signs of access to staff phone numbers and texts; system offline. Unauthenticated RCE NemesIIS (CVE-2026-142748) exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-US-DOJ-EMERGENCY-COMMS |
| Target | US Department of Justice (emergency communications system, USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.16 |
| Type | Unauthorized access |
| Damage | Signs of access to staff phone numbers and texts; system offline |
| Cause | Unauthenticated RCE NemesIIS (CVE-2026-142748) exploited |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The US Department of Justice confirmed on December 16 that the system it uses to alert staff in emergencies was breached, and took it offline. [Reported]
- Exposed attacker logs suggest access to databases believed to hold employees' phone numbers and text messages. The department called it a legacy system already being decommissioned and reported no significant disruption. [Reported]
- Reuters reported about 80 US government entities hit in the same wave, including NASA, the Department of Energy, the National Park Service and the Patent and Trademark Office. [Reported]

## 2. Attack Techniques

- Attackers exploited NemesIIS (CVE-2026-142748) in classic ASP.NET on Microsoft IIS. One malicious HTTP request runs code without authentication; it was used after the December 8 patch. [Reported] ([BleepingComputer, US Justice Department confirms cyberattack amid AI hacking wave (2026.12)](https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/))
- Gambit Security found the breach in exposed logs of ARTEX, an AI-powered penetration testing tool, and notified the department. [Reported] ([BleepingComputer, US Justice Department confirms cyberattack amid AI hacking wave (2026.12)](https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/))
- Where we looked: BleepingComputer.

## 3. Prevention Checkpoints

- **Retire legacy systems:** Cut external access to systems being retired first, and patch any that remain on the same deadline as live ones.
- **Check for NemesIIS:** Apply the December 8 patch to IIS servers and hunt for webshells and SYSTEM-level execution from before the patch.

## References

- BleepingComputer, US Justice Department confirms cyberattack amid AI hacking wave (2026.12.16): https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
