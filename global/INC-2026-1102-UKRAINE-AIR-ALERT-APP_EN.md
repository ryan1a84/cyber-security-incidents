# [Incident Record] Ukraine air raid alert app (Ukraine)

> Summary: Fake safety messages sent through the government air raid alert app. Intrusion path undisclosed, Russia-linked hackers blamed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1102-UKRAINE-AIR-ALERT-APP |
| Target | Ukraine air raid alert app (Ukraine) |
| Category | Overseas |
| Occurred | 11.1 (Sunday night) |
| Disclosed | 11.2 |
| Type | Service tampering |
| Damage | Fake safety messages sent through the government air raid alert app |
| Cause | Intrusion path undisclosed, Russia-linked hackers blamed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Fake public safety messages went out through the Ukrainian government's Air Alert app on Sunday night, and the government confirmed a cyberattack [Official].
- Something similar happened to a Russian early warning app early the next morning, and President Zelensky said Ukraine had retaliated [Reported].

## 2. Attack Techniques

- The fake alerts were sent from the Ukrainian government app, and the government confirmed the attack. [Official] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- Reports attributed it to Russian hackers and treated it as part of the same hybrid warfare trend as recent tampering with refrigeration at European supermarkets and blood centers. [Reported] ([BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11)](https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BankInfoSecurity weekly roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking accounts and permissions on the public alert sending console and the send approval process.
- **Sending anomalies:** Block bulk sends with unusual content or timing via two-person approval or automatic hold.

## References

- BankInfoSecurity, Breach Roundup: Hybrid Warfare in Europe Heats Up (2026.11.5): https://www.bankinfosecurity.com/breach-roundup-hybrid-warfare-in-europe-heats-up-a-33310

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
