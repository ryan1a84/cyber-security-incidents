# [Incident Record] Nimblebites (님블바이츠) (Super-B)

> Summary: All Super-B accounts affected; wallet addresses, chats and payment data. External attack on the game server; how is still under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-NIMBLEBITES-SUPERB |
| Target | Nimblebites (님블바이츠) (Super-B) |
| Category | Domestic Game |
| Occurred | 12.12–12.16 |
| Disclosed | 12.17 |
| Type | External attack on game server |
| Damage | All accounts; Steam/Epic account IDs, wallet addresses, chats, payment data |
| Cause | External attack on the game server; external calls to the abused function restricted; under investigation |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-21 |

## 1. Incident Overview

- 12.12 afternoon – 12.16: The game server was attacked from outside and data leaked. On 12.16 the company confirmed the leak and blocked the attack. [Reported]
- 12.17: It announced the leak and reported to KISA. On 12.18 it widened the notice. Affected are all users who created a Super-B account by 12.16; the total number was not disclosed. [Reported]
- Leaked items: Steam or Epic Games account ID and display name, nickname, country and language, access IP and time. For users of the related features: crypto wallet address, in-game chat, order number, payment processor user number, items bought, amount and time. The company said it did not store passwords, card or bank data on the server. [Reported]

## 2. Attack Techniques

- The company only said it was attacked from outside and did not disclose the technique. [Reported] ([Dailysecu (데일리시큐), Nimblebites 'Super-B' game server hacked… crypto wallet addresses, chats and payment data leaked (2026.12.20)](https://www.dailysecu.com/news/articleView.html?idxno=210376))
- It restricted external calls to the function abused in the attack and replaced all DB passwords and server access keys. A server function reachable from outside may have been the entry point. [Reported·Inferred] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210376))
- Where we looked: Dailysecu report. The company's original notice was not obtained.

## 3. Prevention Checkpoints

- **Exposed server functions:** Close operations and admin functions of the game server to outside calls, and check account permissions on every call. (based on inferred path)
- **Secrets:** Keep DB passwords and server access keys out of code and config, and rotate them from a secrets store.
- **Follow-on harm:** Warn players in notices and support channels about phishing and impersonation that uses leaked wallet addresses, chats and payment records.

## References

- Dailysecu (데일리시큐), Nimblebites 'Super-B' game server hacked… crypto wallet addresses, chats and payment data leaked (2026.12.20): https://www.dailysecu.com/news/articleView.html?idxno=210376

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
