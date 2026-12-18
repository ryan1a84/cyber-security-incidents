# [Incident Record] Korea Information & Communications (한국정보통신) (KICC)

> Summary: Merchant business names, business registration numbers, representative names and MIDs; scale undisclosed. Unauthorized access to merchant server, vulnerability undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1123-KICC |
| Target | Korea Information & Communications (KICC) |
| Category | Domestic |
| Occurred | 11.20 |
| Disclosed | 11.23 |
| Type | Unauthorized server access |
| Damage | Merchant business names, business registration numbers, representative names and MIDs; scale undisclosed |
| Cause | Unauthorized access to merchant server, vulnerability undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Unauthorized access to merchant server, vulnerability undisclosed
- 11.20 Around 17:31 an unauthorized external user attempted to access the merchant server [Official]
- Attacker IP blocked at 18:21 the same day, taking about 50 minutes [Official]
- Included partner simple-payment transaction history and transaction numbers; concerns about forged settlement accounts [Reported]
- Not confirmed: whether it is among the 40 companies cited by the Financial Services Commission is unknown, as company names were not disclosed.

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu and Electronic Times articles; search 'Korea Information & Communications KICC hacking merchant server vulnerability'; search 'KICC merchant information leak unauthorized access vulnerability'; Electronic Times exclusive 11.25 (only says a VAN company was breached after a PG company, without naming the earlier PG company or whether it was the same attacker); extended search 'KICC merchant server hacking settlement account PIPC investigation'; search 'Korea Information & Communications hacking police investigation, FSS inspection, ARTEX'

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check external access paths to merchant servers and authentication of admin accounts.
- **Settlement account changes:** Require separate identity verification for changes to merchant settlement accounts.

## References

- Dailysecu (데일리시큐), Korea Information & Communications (KICC) hacked, unauthorized access to merchant server (2026.11.25): https://www.dailysecu.com/news/articleView.html?idxno=209734
- Electronic Times (전자신문), [Exclusive] After a PG company, a VAN company too… Korea Information & Communications also breached (2026.11.25): https://www.etnews.com/20261125000064

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
