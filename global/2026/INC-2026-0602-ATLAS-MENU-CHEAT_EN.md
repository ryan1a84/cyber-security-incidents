# [Incident Record] Atlas Menu (GTA V and CS2 cheat-selling service, country unknown)

> Summary: DB of about 64,000 cheat user accounts published on GitHub. Attacker claims to have taken over the whole system for revenge.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0602-ATLAS-MENU-CHEAT |
| Target | Atlas Menu (GTA V and CS2 cheat-selling service, country unknown) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.2 |
| Type | Data leak |
| Damage | Emails, IPs and bcrypt passwords of about 64,000 accounts |
| Cause | Claimed system takeover, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The member DB of Atlas Menu, which sold paid cheats for GTA V and Counter-Strike 2, was released in a public GitHub repository [Reported].
- Have I Been Pwned added about 64,000 accounts. No official statement from the service has been confirmed [Reported].
- It is not a game company breach, but because cheat users' emails and IPs came out all at once, the material could also be used on the game company side as grounds for tracking and sanctioning cheaters [Inferred].

## 2. Attack Techniques

- The attacker claimed to have "taken over the entire Atlas system," saying the motive was revenge against an operator they said had scammed them. [Claimed] ([Help Net Security, Atlas Menu cheat service data breach (2026.6)](https://www.helpnetsecurity.com/2026/06/02/atlas-menu-cheat-service-data-breach/))
- Leaked items are emails, usernames, IP addresses, customer support tickets and bcrypt-hashed passwords. [Reported] ([Help Net Security, Atlas Menu cheat service data breach (2026.6)](https://www.helpnetsecurity.com/2026/06/02/atlas-menu-cheat-service-data-breach/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Help Net Security (based on the HIBP listing), Data Breaches Digest week 23 list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Small services operating member and payment DBs should start by checking admin accounts and external exposure of the DB.
- **Game company perspective:** When matching leaked cheat user identifiers (IPs, emails) against your own accounts, first establish the legal basis for processing the personal data.

## References

- Help Net Security, Atlas Menu cheat service data breach (2026.6.2): https://www.helpnetsecurity.com/2026/06/02/atlas-menu-cheat-service-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
