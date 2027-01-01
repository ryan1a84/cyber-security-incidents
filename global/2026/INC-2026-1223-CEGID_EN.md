# [Incident Record] Cegid (accounting software; CRB and CSB bank links, France)

> Summary: Bank links down; about 22,000 customers of online bank Qonto affected. Security problem in bank link services; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-CEGID |
| Target | Cegid (accounting software; CRB and CSB bank links, France) |
| Category | Overseas |
| Occurred | 12.20 |
| Disclosed | 12.23 |
| Type | Service disruption |
| Damage | Bank links down; about 22,000 customers of online bank Qonto affected |
| Cause | Security problem in bank link services; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.20: Problems were found in two services that pass statements and payment orders, and both were stopped. Cegid has 750,000 customers. [Reported]
- Downstream: Qonto reported low-value test payments on some accounts via the Cegid link. It would not say whether any succeeded. [Reported]

## 2. Attack Techniques

- Attackers tested small payments on bank accounts through the Cegid link. How Cegid was breached is undisclosed. [Reported] ([The Record, Hackers test bank accounts after cyberattack on French accounting firm (2026.12.23)](https://therecord.media/hackers-test-bank-accounts-after-cyberattack-on-french-accounting-firm))
- Where we looked: The Record.

## 3. Prevention Checkpoints

- **Bank links:** Split read and payment rights given to accounting software, and approve each payment.
- **Small tests:** Revoke link tokens at once when small payments repeat.

## References

- The Record, Hackers test bank accounts after cyberattack on French accounting firm (2026.12.23): https://therecord.media/hackers-test-bank-accounts-after-cyberattack-on-french-accounting-firm

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
