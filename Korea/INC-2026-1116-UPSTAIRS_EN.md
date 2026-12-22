# [Incident Record] Upstairs (업스테어스) (used phone purchase and inventory management system)

> Summary: KT M&S Reborn customers' names, phone numbers and bank account numbers; scale undisclosed. External hacking, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-UPSTAIRS |
| Target | Upstairs (used phone purchase and inventory management system) |
| Category | Domestic |
| Occurred | 11.14 |
| Disclosed | 11.16 |
| Type | Hacking (path undisclosed) |
| Damage | KT M&S Reborn customers' names, phone numbers and bank account numbers; scale undisclosed |
| Cause | External hacking, intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.14: A hacking incident occurred at Upstairs, and the company reportedly reported the intrusion to KISA. [Reported]
- 11.16: It was reported that KT M&S had entrusted Upstairs with managing purchase data for its used phone brand 'Reborn' (리본), so Reborn customers' names, phone numbers, bank account numbers, etc. were leaked, and that KT M&S was notifying them individually by text message. The number of affected people, the full list of items and whether Phongabi (폰가비) user data was leaked have not been confirmed. [Reported]

## 2. Attack Techniques

- Reports said only that it was a hacking attack; the intrusion path and method were not disclosed. [Reported] ([MTN, [Exclusive] Used phone platform Upstairs hacked… 'Reborn' customer data also leaked (2026.11.16)](https://news.mtn.co.kr/article/2026111618240476812))
- Upstairs supplies an inventory management and trading system (Junggabi, 중가비) to other used phone businesses, and client data was stored there too, so the damage spread to the customers of the outsourcing companies. [Reported] ([MTN, [Exclusive] Used phone platform Upstairs hacked… 'Reborn' customer data also leaked (2026.11.16)](https://news.mtn.co.kr/article/2026111618240476812))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: MTN; web search (Upstairs Phongabi hacking)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check externally exposed screens and APIs and admin account access logs of the solution servers holding each client's purchase data.
- **Cause undisclosed:** Separately warn customers whose bank account numbers leaked about contacts impersonating refunds or settlements, and confirm the scope of damage together with the outsourcing companies (KT M&S, etc.).

## References

- MTN, [Exclusive] Used phone platform Upstairs hacked… 'Reborn' customer data also leaked (2026.11.16): https://news.mtn.co.kr/article/2026111618240476812

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
