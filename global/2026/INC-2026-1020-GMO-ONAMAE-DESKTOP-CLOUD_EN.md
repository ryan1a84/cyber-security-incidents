# [Incident Record] GMO Internet (Onamae.com Desktop Cloud, Japan)

> Summary: Malicious programs on up to 27,000 Onamae.com Desktop Cloud customer servers, service fully suspended. USD 50 million demand reported.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1020-GMO-ONAMAE-DESKTOP-CLOUD |
| Target | GMO Internet (Onamae.com Desktop Cloud, Japan) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.20 |
| Type | Ransomware |
| Damage | Malicious programs on up to 26,739 customer servers, all plans suspended |
| Cause | Malicious programs installed in customer environments; path undisclosed (reports of a vulnerability flagged 2 years earlier) |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- GMO Internet confirmed on October 20 that an outsider had installed malicious programs in some customer environments of Onamae.com Desktop Cloud [Official].
- Up to 26,739 customer servers were affected, and from 4 a.m. on October 21 servers were taken down one after another, stopping all plans [Official].
- Warnings of client company data leaks followed, and there are reports that the attacker demanded USD 50 million, which was not paid [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The intrusion method and type of malicious program had not been disclosed as of the BleepingComputer report. [Reported] ([BleepingComputer, Japan's Onamae Desktop Cloud hacked, up to 27,000 servers affected (2026.10.21)](https://bleepingcomputer.com/news/security/japans-onamae-desktop-cloud-hacked-up-to-27-000-servers-affected))
- Comparitech summarized that the company apologized for not properly fixing a vulnerability flagged 2 years earlier. [Reported] ([Comparitech, Ransomware roundup: October 2026 (2026.11)](https://www.comparitech.com/news/ransomware-roundup-october-2026/))
- Where we looked: BleepingComputer report covering the company notice, Comparitech October ransomware roundup (could not open the original apology).

## 3. Prevention Checkpoints

- **Flagged vulnerabilities:** Track vulnerabilities raised by external reports and inspections to closure, with remediation deadlines and re-inspection. (based on inferred path)
- **Customer environment isolation:** Divide privileges so the desktop cloud management layer cannot deploy programs to many customer servers at once.
- **Reduce damage:** Store customer server backups in isolation, under different privileges from the management layer.

## References

- BleepingComputer, Japan's Onamae Desktop Cloud hacked, up to 27,000 servers affected (2026.10.21): https://bleepingcomputer.com/news/security/japans-onamae-desktop-cloud-hacked-up-to-27-000-servers-affected
- Comparitech, Ransomware roundup: October 2026 (2026.11): https://www.comparitech.com/news/ransomware-roundup-october-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
