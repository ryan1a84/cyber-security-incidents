# [Incident Record] BossAI AI agent attacks (11 countries including Taiwan, Mexico, Thailand)

> Summary: About 10 organizations breached; emergency medical records and other data leaked. Reconnaissance, scanning and exploitation automated with 12 AI agents.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-BOSSAI-CAMPAIGN |
| Target | BossAI AI agent attacks (11 countries including Taiwan, Mexico, Thailand) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.12 |
| Type | Data leak |
| Damage | About 10 organizations breached; emergency medical records and other data leaked |
| Cause | Reconnaissance, scanning and exploitation automated with 12 AI agents |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Acronis announced that a lone attacker in Hualien, Taiwan, used 12 AI agents (9 in operation) to automatically attack hundreds of organizations in 11 countries [Reported].
- About 10 organizations in Taiwan, Mexico and Thailand suffered unauthorized access or data theft, and emergency dispatch records for 7 districts of Taipei and emergency medical records since 2018 were leaked [Reported].

## 2. Attack Techniques

- The attacker connected Nmap, SQLmap and Metasploit through an open-source penetration testing framework and MCP servers to automate everything from reconnaissance to attack. [Reported] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- When commercial AI models refused some requests, the attacker used a modified model hosted locally. [Reported] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- Targets included government, banks, military, universities and commercial platforms, and there were many false positives. [Reported] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))

## 3. Prevention Checkpoints

- **Known vulnerabilities:** First eliminate, through external testing, web vulnerabilities such as SQL injection that automated tools catch (based on inferred path).
- **Automated scanning:** Group and block bursts of consecutive scan/attack requests over a short time at the WAF/IPS.
- **Medical records:** Keep emergency/medical record systems from being directly reachable from the internet.

## References

- BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11.12): https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
