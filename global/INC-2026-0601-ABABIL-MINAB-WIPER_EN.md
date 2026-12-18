# [Incident Record] Iran-linked 'Ababil of Minab' destructive attacks (USA, Israel, Türkiye)

> Summary: VMs, DBs and backups deleted at LA Metro and others. Reported as the work of a group linked to Iran's intelligence ministry.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0601-ABABIL-MINAB-WIPER |
| Target | Iran-linked 'Ababil of Minab' destructive attacks (USA, Israel, Türkiye) |
| Category | Overseas |
| Occurred | Unknown |
| Disclosed | 6.1 |
| Type | Service disruption |
| Damage | VMs, DBs and backups deleted at LA Metro and others |
| Cause | Intrusion via remote desktop, then destruction including backups |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A group apparently linked to Iran's Ministry of Intelligence and Security (MOIS) wiped systems and backups at US transit agencies and companies and at Israeli and Turkish organizations [Reported].
- Victims: LA Metro, South Florida Regional Transportation Authority, UNIMAC, vehicle tracking service Vyncs, Israeli and Turkish media, universities and insurers.
- This is not ransomware demanding money but a destructive attack that blocks recovery itself. If backups can be deleted with operations accounts, it cannot be stopped [Inferred].

## 2. Attack Techniques

- It became known through a report published on June 1 by security firm Gambit Security; the attackers used the pro-Iran persona 'Ababil of Minab'. [Reported] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))
- Based on forensic evidence, it was linked to Black Shadow, which the Israel National Cyber Directorate considers part of MOIS. [Reported] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))
- At the South Florida Regional Transportation Authority, the attackers came in through remote desktop access via a proxy. Initial access paths at other victims were not reported. [Reported] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))
- At LA Metro they shut down and deleted VMs through the agency's virtualization platform; at Vyncs they deleted DBs on 58 SQL Servers with a Python script and manually deleted 16 daily backups. [Reported] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))
- They swept drives and shared folders with their own C++ tool FileFiend and sent the data to C2, and in one incident refined a destruction script with an AI chatbot. [Reported] ([Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6)](https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/))

## 3. Prevention Checkpoints

- **Remote access:** Move internet-exposed RDP behind VPN and MFA, and block proxy and overseas IP access. (based on inferred path)
- **Virtualization management:** Catch bulk VM shutdowns and deletions by hypervisor admin accounts with real-time alerts.
- **Backups:** Keep separate offline/immutable backups that cannot be deleted with operations accounts.

## References

- Cyber Security News, Iran-linked hackers destroy IT, backups and recovery systems (2026.6.1): https://cybersecuritynews.com/iran-linked-hackers-destroy-it-backups-and-recovery-systems/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
