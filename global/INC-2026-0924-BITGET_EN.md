# [Incident Record] Bitget cryptocurrency exchange (Asia)

> Summary: A zero-day in a security product in use gave entry to the internal management system, where fake withdrawal commands were injected. About 388 million dollars stolen; North Korea suspected.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0924-BITGET |
| Target | Bitget cryptocurrency exchange (Asia) |
| Category | Overseas |
| Occurred | 9.24 |
| Disclosed | 9.24 |
| Type | Theft of funds |
| Damage | About 388 million dollars stolen from hot and warm wallets |
| Cause | Withdrawal commands forged via a zero-day in a third-party security product |
| Impact Scale | Large |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Bitget is a large cryptocurrency exchange. Unauthorized transfers from hot and warm wallets occurred on September 24, and the CEO disclosed how the attack happened on September 28 [Official]. The company said customer balances were not affected and losses would be covered by its protection fund [Official].

## 2. Attack Techniques

- The attacker accessed the internal management system through a flaw in a third-party security product Bitget used (described by the CEO as a zero-day; product name not disclosed). [Official] ([The Hacker News, Bitget says attacker exploited third-party security product (2026.9)](https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html))
- With this access, fake withdrawal commands were inserted into the wallet backend service, using legitimate credentials and disguised as routine management tasks to bypass risk controls. [Official] ([The Hacker News, Bitget says attacker exploited third-party security product (2026.9)](https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html))
- At 18:31 (UTC) on September 24, 2 small test transfers below the risk control threshold went out without alerts, and large transfers were executed about 30 minutes later. [Official] ([The Hacker News, Bitget says attacker exploited third-party security product (2026.9)](https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html))
- No private keys leaked and the cold wallets were untouched; the amount stolen was about 388 million dollars. [Official] ([Kaseya, The week in breach news 09/30/26 (2026.9)](https://www.kaseya.com/blog/the-week-in-breach-news-09-30-26/))
- The company suspected North Korean hackers, and TRM Labs saw overlap with TraderTraitor-related wallets but did not confirm it. [Reported] ([The Hacker News, Bitget says attacker exploited third-party security product (2026.9)](https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html))

## 3. Prevention Checkpoints

- **Withdrawal path:** Execute withdrawal commands coming from the backend only after the wallet system re-verifies signatures and multi-party approval.
- **The security product itself:** Treat security products attached to the internal management network as attack surface too, and separately restrict access to their management interfaces.
- **Threshold splitting:** Correlate and block the pattern of small test transfers just below the threshold followed by large withdrawals.

## References

- The Hacker News, Bitget says attacker exploited third-party security product (2026.9.28): https://thehackernews.com/2026/09/bitget-says-attacker-exploited-third.html
- Kaseya, The week in breach news 09/30/26 (2026.9.30): https://www.kaseya.com/blog/the-week-in-breach-news-09-30-26/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
