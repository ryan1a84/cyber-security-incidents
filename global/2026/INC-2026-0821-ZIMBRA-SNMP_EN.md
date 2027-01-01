# [Incident Record] Mass exploitation of Zimbra mail server SNMP vulnerability CVE-2026-73570 (multiple countries)

> Summary: 274 Zimbra servers compromised, over 8,200 unpatched. SNMP notification command injection (unauthenticated RCE) left unpatched.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0821-ZIMBRA-SNMP |
| Target | Mass exploitation of Zimbra mail server SNMP vulnerability CVE-2026-73570 (multiple countries) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 8.17 |
| Type | Mass vulnerability exploitation |
| Damage | 274 Zimbra servers compromised, over 8,200 unpatched |
| Cause | SNMP notification command injection (unauthenticated RCE) left unpatched |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- A command injection vulnerability (CVE-2026-73570) in the SNMP component of Zimbra Collaboration Suite was used in real attacks. CISA added it to KEV on August 21, and Shadowserver confirmed 274 compromised servers in a scan on the 22nd [Official][Reported].

## 2. Attack Techniques

- It is a command injection vulnerability allowing unauthenticated remote code execution on installations with SNMP notifications enabled; the 10.1.20 patch was released on July 20. [Reported] ([BleepingComputer, Hackers breached over 270 Zimbra servers in ongoing attacks (2026.08)](https://www.bleepingcomputer.com/news/security/hackers-breached-over-270-zimbra-servers-in-ongoing-attacks/))
- CERT Polska first warned of active exploitation on August 17, and CISA added it to KEV on August 21, ordering federal agencies to patch by the 24th. [Official] ([CERT Polska, Zimbra Collaboration Suite active exploitation notice (2026.8.17)](https://moje.cert.pl/komunikaty/2026/145/aktywnie-wykorzystywana-podatnosc-w-zimbra-collaboration-suite/))
- Attackers can execute commands with zimbra user privileges to install web shells, steal mail and gain persistence; traces include JSP files in Jetty webapps and /tmp and service state change logs. [Reported] ([Cyber Security News, Zimbra Collaboration Suite Vulnerability Actively Exploited in the Wild (2026.08)](https://cybersecuritynews.com/zimbra-collaboration-suite-vulnerability-exploited/))
- As of August 22, 274 compromised servers and over 8,200 unpatched exposed servers were counted. [Reported] ([BleepingComputer, Hackers breached over 270 Zimbra servers in ongoing attacks (2026.08)](https://www.bleepingcomputer.com/news/security/hackers-breached-over-270-zimbra-servers-in-ongoing-attacks/))

## 3. Prevention Checkpoints

- **Patching:** Upgrade Zimbra to 10.1.20 or later, and turn off SNMP notifications (snmp_notify) if not in use.
- **Trace review:** Check JSP and /tmp files created by the zimbra account in the last 30 days and service restart records in zimbra.log.
- **Reduce damage:** Have a key rotation procedure that assumes mailbox and signing key leakage if a mail server is compromised.

## References

- BleepingComputer, Hackers breached over 270 Zimbra servers in ongoing attacks (2026.08.25): https://www.bleepingcomputer.com/news/security/hackers-breached-over-270-zimbra-servers-in-ongoing-attacks/
- Cyber Security News, Zimbra Collaboration Suite Vulnerability Actively Exploited in the Wild (2026.08.24): https://cybersecuritynews.com/zimbra-collaboration-suite-vulnerability-exploited/
- CERT Polska, Zimbra Collaboration Suite active exploitation notice (2026.8.17): https://moje.cert.pl/komunikaty/2026/145/aktywnie-wykorzystywana-podatnosc-w-zimbra-collaboration-suite/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
