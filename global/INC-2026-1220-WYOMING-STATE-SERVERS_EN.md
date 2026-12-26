# [Incident Record] State of Wyoming government web servers (USA)

> Summary: Governor, Secretary of State and other state sites offline. AI-assisted tools probed and exploited web app and server flaws.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-WYOMING-STATE-SERVERS |
| Target | State of Wyoming government web servers (USA) |
| Category | Overseas |
| Occurred | 12.20 |
| Disclosed | 12.20 |
| Type | Unauthorized access |
| Damage | Governor, Secretary of State and other state sites offline |
| Cause | AI-assisted tools probed and exploited web app and server flaws |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Wyoming detected unauthorized activity on state web servers early on December 20, then isolated and shut down the affected servers. [Reported]
- The governor's website and some Secretary of State online services went down. Whether personal data was accessed is under investigation, with no sign so far that data was taken. [Reported]
- Servers and applications are being restored in phases, each after its own technical assessment and fix. [Reported]

## 2. Attack Techniques

- The state technology agency said preliminary forensics show attackers used automated, AI-assisted tools to find and exploit weaknesses in state web applications and servers. [Reported] ([StateScoop, Wyoming links weekend cyberattack to AI-assisted exploitation of server vulnerabilities (2026.12)](https://statescoop.com/wyoming-links-weekend-cyberattack-to-ai-assisted-exploitation-of-server-vulnerabilities/))
- The specific vulnerabilities used were not disclosed. [Reported] ([StateScoop, Wyoming links weekend cyberattack to AI-assisted exploitation of server vulnerabilities (2026.12)](https://statescoop.com/wyoming-links-weekend-cyberattack-to-ai-assisted-exploitation-of-server-vulnerabilities/))
- Where we looked: StateScoop, DysruptionHub.

## 3. Prevention Checkpoints

- **Patch exposed servers:** Set up an emergency patch process that closes disclosed flaws on internet-facing servers within hours to a day.
- **Block automated scanning:** Use a WAF and rate limits to filter bursts of vulnerability probing.

## References

- StateScoop, Wyoming links weekend cyberattack to AI-assisted exploitation of server vulnerabilities (2026.12.22): https://statescoop.com/wyoming-links-weekend-cyberattack-to-ai-assisted-exploitation-of-server-vulnerabilities/
- DysruptionHub, Wyoming takes state websites offline after cyberattack (2026.12.20): https://dysruptionhub.com/wyoming-state-government-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
