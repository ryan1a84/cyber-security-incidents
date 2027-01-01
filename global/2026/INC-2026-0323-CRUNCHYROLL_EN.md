# [Incident Record] Crunchyroll (USA)

> Summary: Anime streaming customer support tickets leaked. Claim that the attacker entered Zendesk using an agent account at the outsourced BPO (Telus).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0323-CRUNCHYROLL |
| Target | Crunchyroll (USA) |
| Category | Overseas |
| Occurred | 3.12 |
| Disclosed | 3.23 |
| Type | Data leak |
| Damage | Customer support ticket leak confirmed; claims of 8 million records and 6.8 million emails |
| Cause | Okta SSO hijacked via malware on an outsourced agent's PC (claimed) |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Sony-affiliated anime streaming service Crunchyroll said on March 23 that it was investigating a hacker's claim and that the leaked information was "primarily customer support ticket data" [Official].
- The attacker claimed to have taken about 8 million tickets and 6.8 million unique emails and to have demanded 5 million dollars [Claimed].
- Since the scale is only claimed, it was recorded one level lower as "Medium." Customer support vendor Telus Digital confirmed a separate breach the same month [Inferred].

## 2. Attack Techniques

- The company said the information was mainly limited to customer support ticket data and there was no sign of persistent access. [Official] ([BleepingComputer, Crunchyroll probes breach after hacker claims to steal 6.8M users' data (2026.3)](https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/))
- The attacker claimed to have planted malware on the PC of an employee at Telus, the BPO handling customer support, and obtained that agent's Okta SSO account. [Claimed] ([BleepingComputer, Crunchyroll probes breach after hacker claims to steal 6.8M users' data (2026.3)](https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/))
- The attacker claimed to have used that account to access Zendesk, Slack, Google Workspace mail and more, breaking in on March 12 and losing access 24 hours later. [Claimed] ([BleepingComputer, Crunchyroll probes breach after hacker claims to steal 6.8M users' data (2026.3)](https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/))

## 3. Prevention Checkpoints

- **Outsourced agent accounts:** Allow BPO agent SSO logins only from company-managed devices, and keep session times short (based on inferred path).
- **Bulk ticket queries:** Block immediately when a single agent exports more tickets than usual.
- **Ticket data minimization:** Mask personal data left in customer support tickets and delete old tickets.

## References

- BleepingComputer, Crunchyroll probes breach after hacker claims to steal 6.8M users' data (2026.3.23): https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
