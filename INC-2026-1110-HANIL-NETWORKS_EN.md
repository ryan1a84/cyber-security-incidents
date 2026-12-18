# [Incident Record] Hanil Networks (한일네트웍스) (IT infrastructure subsidiary of the Ubase (유베이스) group)

> Summary: Some managed servers infected, no sign of data leak confirmed. Intrusion path and ransomware strain undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1110-HANIL-NETWORKS |
| Target | Hanil Networks (IT infrastructure subsidiary of the Ubase group) |
| Category | Domestic |
| Occurred | 11.2 |
| Disclosed | 11.10 |
| Type | Ransomware |
| Damage | Some managed servers infected, no sign of data leak confirmed |
| Cause | Intrusion path and ransomware strain undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.2: Some servers managed by Hanil Networks were hit by a ransomware attack; the company said it blocked it immediately and took measures to prevent spread to the remaining servers. [Reported]
- 11.6: It was reported that financial authorities had asked financial institutions to submit self-check results on whether they were affected by the 6th. [Reported]
- 11.10: The company said no sign was found that important information, including personal information, had left the company, and that all centers were operating normally. A large card company rumored to be affected also said its own check found no intrusion damage. [Reported]

## 2. Attack Techniques

- The ransomware strain, the attacker and the intrusion path were not disclosed. [Reported] ([Boannews (보안뉴스), Hanil Networks hit by ransomware... "Blocked immediately, no leak damage" (2026.11.10)](https://www.boannews.com/news/articleView.html?idxno=147152))
- The company said it restored the DB and strengthened server security, confirmed normal operation through SK Shieldus, and that an external security firm is conducting a detailed analysis. [Reported] ([Boannews, Hanil Networks hit by ransomware... "Blocked immediately, no leak damage" (2026.11.10)](https://www.boannews.com/news/articleView.html?idxno=147152))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: 'Hanil Networks ransomware Ubase'; 'Boannews Hanil Networks server ransomware attack November'; Boannews domain search → 11.10 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since the company runs infrastructure for financial clients such as card companies, first check the infected servers and the segments connecting to clients (remote management accounts, VPN), and share the analysis results with clients.
- **Cause undisclosed:** Actually test per-client server recovery from offline backups, and split the management network by client so that an infection in one place does not spread.

## References

- Boannews, Hanil Networks hit by ransomware... "Blocked immediately, no leak damage" (2026.11.10): https://www.boannews.com/news/articleView.html?idxno=147152

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
