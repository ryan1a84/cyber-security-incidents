# [Incident Record] AFC Ajax (Netherlands)

> Summary: Vulnerability in the football club's fan system made it possible to hijack season tickets and change stadium ban records. APIs and a shared key were the problem.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0326-AJAX |
| Target | AFC Ajax (Netherlands) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.26 |
| Type | Data leak |
| Damage | Emails of hundreds of fans viewed; season ticket transfers and stadium ban records could be changed |
| Cause | Fan data accessed via exposed API and shared key |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Dutch football club Ajax said a hacker gained unauthorized access to part of its IT systems [Official].
- The club said only a few hundred emails and the names and dates of birth of fewer than 20 people under stadium bans were viewed, but an RTL journalist claimed more than 300,000 accounts could be viewed [Reported].

## 2. Attack Techniques

- A hacker exploited a vulnerability in the IT systems, and the club learned of the problem through a journalist who had been tipped off by the hacker. [Reported] ([BleepingComputer, Ajax football club hack exposed fan data, enabled ticket hijack (2026.3)](https://www.bleepingcomputer.com/news/security/ajax-football-club-hack-exposed-fan-data-enabled-ticket-hijack/))
- RTL reported that the APIs and a shared key gave broad access to fan data, and in a demonstration a VIP season ticket was transferred to someone else within seconds. [Reported] ([BleepingComputer, Ajax football club hack exposed fan data, enabled ticket hijack (2026.3)](https://www.bleepingcomputer.com/news/security/ajax-football-club-hack-exposed-fan-data-enabled-ticket-hijack/))
- RTL claimed 42,000 season tickets and 538 stadium ban records could be manipulated. [Claimed] ([BleepingComputer, Ajax football club hack exposed fan data, enabled ticket hijack (2026.3)](https://www.bleepingcomputer.com/news/security/ajax-football-club-hack-exposed-fan-data-enabled-ticket-hijack/))

## 3. Prevention Checkpoints

- **Remove shared keys:** Eliminate API keys shared across multiple functions and replace them with per-user tokens and object-level authorization checks.
- **Transfer and change audits:** Require identity verification for season ticket transfers and stadium ban record changes, and raise alerts on bulk changes.
- **External reports:** Set up a vulnerability reporting channel so that you do not have to learn of issues through journalists.

## References

- BleepingComputer, Ajax football club hack exposed fan data, enabled ticket hijack (2026.3.26): https://www.bleepingcomputer.com/news/security/ajax-football-club-hack-exposed-fan-data-enabled-ticket-hijack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
