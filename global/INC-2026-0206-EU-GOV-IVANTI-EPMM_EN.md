# [Incident Record] European government agencies Ivanti EPMM breach (Netherlands, EU, Finland)

> Summary: Government employees' names and work contact info, up to 50,000 people. Exploitation of Ivanti EPMM zero-days (CVE-2026-1281 and others).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0206-EU-GOV-IVANTI-EPMM |
| Target | European government agencies Ivanti EPMM breach (Netherlands, EU, Finland) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 2.6 |
| Type | Vulnerability exploitation |
| Damage | Government employees' names and work contact info, up to 50,000 people |
| Cause | Exploitation of Ivanti EPMM zero-days (CVE-2026-1281 and others) |
| Impact Scale | Medium |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Zero-days in the mobile device management (MDM) solution Ivanti EPMM were exploited, and the Dutch Data Protection Authority (AP), the Council for the Judiciary, the European Commission, and Finland's government IT center Valtori disclosed breaches one after another [Official]. Employees' names and work contact info were exposed, with Valtori at up to 50,000 people [Reported].

## 2. Attack Techniques

- CVE-2026-1281 and CVE-2026-1340 are CVSS 9.8 vulnerabilities allowing unauthenticated remote code execution, exploited as zero-days before the January 29 patch. [Reported] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))
- At disclosure, only CVE-2026-1281 was confirmed as exploited as a zero-day. Whether CVE-2026-1340 had been exploited was unclear at the time, and CISA added it to KEV only on April 8. [Reported] ([Rapid7, Critical Ivanti EPMM zero-day exploited in the wild (2026.1.30)](https://rapid7.com/blog/post/etr-critical-ivanti-endpoint-manager-mobile-epmm-zero-day-exploited-in-the-wild-eitw-cve-2026-1281-1340), [Cybersecurity Dive, CISA adds second critical flaw in Ivanti EPMM to KEV (2026.4)](https://cybersecuritydive.com/news/cisa-second-critical-flaw-ivanti-epmm-exploited/817080))
- The Dutch AP and Council for the Judiciary confirmed the damage in a report to parliament on February 6; employees' names, work emails, and phone numbers were exposed. [Official] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))
- The European Commission found traces of the attack on its central MDM, blocked it within 9 hours, and said no devices were infected. [Official] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))
- Valtori confirmed the breach on January 30 and said that because deleted data was only 'marked as deleted' and actually retained, information on all agencies that had used the service may have been exposed. [Reported] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))
- There were also cases of dormant payloads planted that wake only on a specific trigger, leading to analysis that it resembles initial access broker (IAB) tactics. [Reported] ([The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2)](https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html))

## 3. Prevention Checkpoints

- **MDM server:** Cut internet exposure of management servers like MDM or restrict access IPs, and apply emergency patches the same day.
- **Post-incident check:** Even after patching, run a separate compromise assessment looking for web shells and dormant payloads.
- **Reducing damage:** Verify that deleted data is actually deleted, and shorten the retention period for personal data accumulated in MDM.

## References

- The Hacker News, Dutch Authorities Confirm Ivanti Zero-Day Exploit (2026.2): https://thehackernews.com/2026/02/dutch-authorities-confirm-ivanti-zero.html
- Rapid7, Critical Ivanti EPMM zero-day exploited in the wild (2026.1.30): https://rapid7.com/blog/post/etr-critical-ivanti-endpoint-manager-mobile-epmm-zero-day-exploited-in-the-wild-eitw-cve-2026-1281-1340
- Cybersecurity Dive, CISA adds second critical flaw in Ivanti EPMM to KEV (2026.4): https://cybersecuritydive.com/news/cisa-second-critical-flaw-ivanti-epmm-exploited/817080

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
