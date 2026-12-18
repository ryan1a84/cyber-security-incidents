# [Incident Record] Cairn AI agent web attacks (USA, Canada, Australia, Japan)

> Summary: Websites of over 100 companies compromised. AI agents automatically probed web vulnerabilities and installed web shells.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1019-CAIRN-AI-AGENT |
| Target | Cairn AI agent web attacks (USA, Canada, Australia, Japan) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 10.19 |
| Type | Compromise campaign |
| Damage | Websites of over 100 companies compromised |
| Cause | AI agents automatically probed for SQL injection, upload flaws and authentication bypass, then installed web shells |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A Reuters report on October 19 revealed large-scale web attacks abusing the open-source AI agent platform Cairn. Over 100 companies including John Deere, SharkNinja and Cummins were breached [Reported].
- Security firm NorForge analyzed Cairn admin panels the attackers had left exposed and found 3 attack groups [Reported].
- The largest, Chinese-speaking group ran more than 1,100 attack projects from 14 dashboards, targeting e-commerce and payment systems in the US, Japan and Australia [Reported].

## 2. Attack Techniques

- The AI agents automatically attempted SQL injection, insecure file upload, deserialization, authentication bypass and SSTI. [Reported] ([Dark Reading, AI Pen-Test Tool Cairn Abused to Automate Massive Attack Spree (2026.10.20)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-abuse-ai-pen-test-tool-cairn))
- Some tasks included instructions to plant web shells to secure persistent access. [Reported] ([Dark Reading, AI Pen-Test Tool Cairn Abused to Automate Massive Attack Spree (2026.10.20)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-abuse-ai-pen-test-tool-cairn))
- Targets were chosen by traffic ranking, pre-checked with Playwright and then handed to Cairn. The success rate was about 10%. [Reported] ([SecurityWeek, AI Platform Cairn Abused to Hack Over 100 Organizations (2026.10.20)](https://www.securityweek.com/ai-platform-cairn-abused-to-hack-over-100-organizations/))
- The cost per task was estimated at about 5 dollars on average. [Reported] ([Dark Reading, AI Pen-Test Tool Cairn Abused to Automate Massive Attack Spree (2026.10.20)](https://www.darkreading.com/cyberattacks-data-breaches/hackers-abuse-ai-pen-test-tool-cairn))

## 3. Prevention Checkpoints

- **Web applications:** Regularly check for upload, authentication and input validation vulnerabilities, and block automated attack patterns with a WAF. (based on inferred path)
- **Web shell detection:** Monitor new script files in the web root and abnormal uploads.
- **Payment and admin pages:** Catch page changes with integrity checks.

## References

- SecurityWeek, AI Platform Cairn Abused to Hack Over 100 Organizations (2026.10.20): https://www.securityweek.com/ai-platform-cairn-abused-to-hack-over-100-organizations/
- Dark Reading, AI Pen-Test Tool Cairn Abused to Automate Massive Attack Spree (2026.10.20): https://www.darkreading.com/cyberattacks-data-breaches/hackers-abuse-ai-pen-test-tool-cairn

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
