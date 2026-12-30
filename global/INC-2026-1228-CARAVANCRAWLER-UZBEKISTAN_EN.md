# [Incident Record] CaravanCrawler AI agent intrusions into government, finance and telecom (Uzbekistan)

> Summary: Access logged on 37 systems (one a honeypot); keys and production data exposed. Nationwide AI agent scan, then unpatched flaws, default passwords and open services.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-CARAVANCRAWLER-UZBEKISTAN |
| Target | CaravanCrawler AI agent intrusions into government, finance and telecom (Uzbekistan) |
| Category | Overseas |
| Occurred | 10.12 |
| Disclosed | 12.28 |
| Type | Intrusion campaign |
| Damage | Access logged on 37 systems (one a honeypot); keys and production data exposed |
| Cause | Nationwide AI agent scan, then unpatched flaws, default passwords and open services |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 10.12 to 10.13: In about 16 hours the attacker swept all 224 Uzbek IPv4 prefixes and found 9,378 hosts. [Reported]
- Systems in government, finance, telecom, hosting and business were accessed. Names are redacted. [Reported]
- The figures are the attack tool's own logs, found by Group-IB on the attacker's open server. [Reported]

## 2. Attack Techniques

- The open-source AI pentest tool PentestCode was used. No new flaws were involved. [Reported] ([Group-IB, CaravanCrawler analysis (2026.12.28)](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/))
- Entry points were Exchange ProxyShell, Check Point CVE-2024-24919, Jenkins CVE-2024-23897, Zimbra CVE-2025-68645, default passwords, and open Redis, MongoDB and Consul. [Reported] ([Group-IB, CaravanCrawler analysis (2026.12.28)](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/))
- The agents refused to test stolen logins on government and bank portals. They complied when told to target only Exchange. [Reported] ([Group-IB, CaravanCrawler analysis (2026.12.28)](https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/))
- Where we looked: Group-IB analysis, Boannews.

## 3. Prevention Checkpoints

- **Exposed assets:** Close old known flaws first. AI scans can sweep a whole country within a day.
- **Data services:** Take Redis, MongoDB and Consul off the internet and turn on authentication.

## References

- Group-IB, CaravanCrawler analysis (2026.12.28): https://www.group-ib.com/blog/caravancrawler-ai-agents-uzbekistan/
- Boannews, AI agent scans a whole country in 16 hours (2026.12.29): https://www.boannews.com/news/articleView.html?idxno=148297

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
