# [Incident Record] China-linked UNC6508 breach of REDCap research servers (USA, Canada)

> Summary: Custom backdoor on REDCap servers at multiple North American medical research institutions. Lurked for over 2 years, stealing login credentials and email.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0615-UNC6508-REDCAP |
| Target | China-linked UNC6508 breach of REDCap research servers (USA, Canada) |
| Category | Overseas |
| Occurred | 2023.9 |
| Disclosed | 6.15 |
| Type | Data leak |
| Damage | Login credentials and research email stolen from multiple research institutions |
| Cause | Exposure of old REDCap versions inferred, initial path not determined |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Google Threat Intelligence Group (GTIG) disclosed that the China-linked group UNC6508 had controlled REDCap servers of North American medical research institutions for a long period [Official].
- The first victim was breached in September 2023, and activity continued until November 2025. Google notified multiple victims in the US and Canada [Official].
- The institutions work on everything from new drugs and clinical trials to public health policy and military readiness research, so the goal appears to be theft of research information [Reported].

## 2. Attack Techniques

- The exact initial access path was not identified, but UNC6508 was observed scanning for old vulnerable versions of REDCap. [Reported] ([BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6)](https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/))
- The custom tool InfiniteRed consists of a persistence/update module, a credential harvester on the REDCap login page, and a backdoor that receives commands via HTTP cookies, and it hid by tampering with server system files. [Official] ([BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6)](https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/))
- The group created a malicious 'content compliance rule' in the mail system that BCC'd emails containing medical, advanced technology and military keywords to an external address. [Official] ([BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6)](https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/))
- The names and number of victims were not disclosed. [Reported] ([BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6)](https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/))

## 3. Prevention Checkpoints

- **Research web services:** Include servers run separately by labs, such as REDCap, in the asset inventory and upgrade them to the latest version or take them down (based on inferred path).
- **Server file integrity:** Catch changes to web application system files with integrity checks.
- **Mail rule audit:** Alert on creation of forwarding/BCC rules via admin audit logs.

## References

- BleepingComputer, Chinese hackers breach REDCap servers, steal medical research (2026.6.15): https://www.bleepingcomputer.com/news/security/chinese-hackers-breach-redcap-servers-steal-medical-research/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
