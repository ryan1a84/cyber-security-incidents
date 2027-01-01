# [Incident Record] Beget (hosting, Russia)

> Summary: VPS, S3 and Kubernetes data deleted, 200,000+ customers affected. Wiper run after taking over the management system; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-BEGET-WIPER |
| Target | Beget (hosting, Russia) |
| Category | Overseas |
| Occurred | 11.1 |
| Disclosed | 11.9 |
| Type | Service disruption |
| Damage | VPS, S3 and Kubernetes data deleted, 200,000+ customers affected |
| Cause | Wiper run after taking over the management system; intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Availability (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Russian hosting company Beget, with more than 200,000 customers, said it is rebuilding its entire infrastructure after a wiper attack [Official].
- All VPS binary backups were lost, and the company expected file backups to be usable for only about half of VPS customers [Reported].

## 2. Attack Techniques

- The attacker took over the management system and wiped VPS, S3 and Kubernetes data as well as CDN and IP settings. [Official] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- As of November 9, 60% of shared hosting and 40% of dedicated servers had been restored, and about 1,000 machines were being checked manually. [Official] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- The company said it found no traces of data theft or tampering. [Reported] ([BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11)](https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BankInfoSecurity weekly roundup, Cyber Management Alliance November roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check admin accounts and external access paths of the infrastructure management system.
- **Backup separation:** Keep separate offline/immutable backups that cannot be deleted with management system privileges.

## References

- BankInfoSecurity, Breach Roundup: eMudhra Revokes Eight More Certs (2026.11.12): https://www.bankinfosecurity.com/breach-roundup-emudhra-revokes-eight-more-certs-a-33378
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
