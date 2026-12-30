# [Incident Record] BossAI AI agent attacks (11 countries including Taiwan, Mexico, Thailand)

> Summary: About 10 organizations breached; emergency medical records and other data leaked. Reconnaissance, scanning and exploitation automated with 12 AI agents.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-BOSSAI-CAMPAIGN |
| Target | BossAI AI agent attacks (11 countries including Taiwan, Mexico, Thailand) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.4 |
| Type | Data leak |
| Damage | About 10 organizations breached; emergency medical records and other data leaked |
| Cause | Reconnaissance, scanning and exploitation automated with 12 AI agents |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- On November 4, Acronis announced that a lone attacker in Hualien, Taiwan, used 12 AI agents (9 in operation) to automatically attack hundreds of organizations in 11 countries [Reported].
- About 10 organizations in Taiwan, Mexico and Thailand suffered unauthorized access or data theft, and emergency dispatch records for 7 districts of Taipei and emergency medical records since 2018 were leaked [Reported].

## 2. Attack Techniques

- The attacker connected Nmap, SQLmap and Metasploit through an open-source penetration testing framework and MCP servers to automate everything from reconnaissance to attack. [Reported] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- Confirmed entry points include SQL injection at Thai universities, default root credentials on the database admin panel of a Taiwanese fire-dispatch vendor, and a Taipei fire department medical records platform reachable without login. [Reported] ([Acronis TRU, BOSSAI: Inside the AI attack mesh that targeted Taiwan's emergency services (2026.11.4)](https://www.acronis.com/tru/posts/bossai-inside-the-ai-attack-mesh-that-targeted-taiwans-emergency-services))
- When commercial AI models refused some requests, the attacker used a modified model hosted locally. [Reported] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- Targets included government, banks, military, universities and commercial platforms, and there were many false positives. [Reported] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))

## 3. Prevention Checkpoints

- **Known vulnerabilities:** First eliminate, through external testing, SQL injection, default accounts and screens that open without login.
- **Automated scanning:** Group and block bursts of consecutive scan/attack requests over a short time at the WAF/IPS.
- **Medical records:** Keep emergency/medical record systems from being directly reachable from the internet.

## References

- BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11.12): https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378
- Acronis TRU, BOSSAI: Inside the AI attack mesh that targeted Taiwan's emergency services (2026.11.4): https://www.acronis.com/tru/posts/bossai-inside-the-ai-attack-mesh-that-targeted-taiwans-emergency-services

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
