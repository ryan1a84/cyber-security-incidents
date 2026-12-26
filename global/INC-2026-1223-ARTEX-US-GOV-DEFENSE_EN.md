# [Incident Record] ARTEX AI agents against US government and defense suppliers (USA)

> Summary: 51 agencies targeted, suppliers breached, 12 GB taken. AI agents auto-exploiting exposed uploads and NemesIIS.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-ARTEX-US-GOV-DEFENSE |
| Target | ARTEX AI agents against US government and defense suppliers (USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.23 |
| Type | Intrusion campaign |
| Damage | 51 agencies targeted, suppliers breached, 12 GB taken |
| Cause | AI agents auto-exploiting exposed uploads and NemesIIS |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- SOCRadar analyzed five exposed attacker servers holding AI agent transcripts and stolen data. Five campaigns probed or attacked 51 US government organizations and broke into defense suppliers. [Reported]
- A firearms maker lost 12 GB of backups and uploads, code ran at three defense suppliers, and 1,221 files were taken from a federal foreign-affairs department. [Reported]
- SOCRadar said it found no evidence of state direction. [Reported]

## 2. Attack Techniques

- Humans picked targets while AI agents in ARTEX and its forks (AntiFox, ARTEX MX, SHRIKE) handled scanning, exploitation and documentation. [Reported] ([CyberScoop, Exposed servers reveal how AI agents are going after the US government (2026.12)](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/))
- An exposed file upload led to a full database dump, and NemesIIS was used to plant web shells and gain admin rights on a database server at the foreign-affairs department. [Reported] ([CyberScoop, Exposed servers reveal how AI agents are going after the US government (2026.12)](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/))
- On a Defense Department development platform, agents registered with false identities, one an Air Force colonel, enrolled in MFA and got tokens, but the accounts stayed low-privileged. [Reported] ([CyberScoop, Exposed servers reveal how AI agents are going after the US government (2026.12)](https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/))
- Where we looked: CyberScoop, reports citing SOCRadar and Infrawatch.

## 3. Prevention Checkpoints

- **Scan supplier exposure:** Regularly scan suppliers holding agency data for exposed uploads, backup folders and test servers.
- **Verify self-registration:** Do not issue tokens to self-registered accounts until affiliation is verified.
- **Match machine speed:** Block sessions that try many exploits in quick succession based on behavior, not only IP address.

## References

- CyberScoop, Exposed servers reveal how AI agents are going after the US government (2026.12.24): https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
