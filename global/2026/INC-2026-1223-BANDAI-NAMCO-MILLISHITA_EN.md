# [Incident Record] Bandai Namco Entertainment (THE IDOLM@STER Million Live! Theater Days, Japan)

> Summary: Account identifiers, purchase history, IP and device identifiers of up to about 500,000 accounts. Unauthorized access to the game development environment; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-BANDAI-NAMCO-MILLISHITA |
| Target | Bandai Namco Entertainment (THE IDOLM@STER Million Live! Theater Days, Japan) |
| Category | Overseas Game Company |
| Occurred | 12.17 (confirmed) |
| Disclosed | 12.23 |
| Type | Unauthorized access to development environment |
| Damage | Account identifiers, purchase history, IP and device identifiers of up to about 500,000 accounts |
| Cause | Unauthorized access to the game development environment; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.17: Unauthorized access to the development environment was confirmed. The route was blocked on 12.18. [Reported]
- 12.23: The company announced it. Names, addresses, phones, emails, passwords and card numbers were said not to be included. The service runs normally. [Reported]

## 2. Attack Techniques

- Player purchase history and device identifiers leaked from the development environment. [Reported] ([ITmedia NEWS, 「ミリシタ」開発環境に不正アクセス、最大約50万アカウントの情報漏えい 課金履歴など (2026.12.24)](https://www.itmedia.co.jp/news/article/2612/24/2000004359/))
- The intrusion method and flaw type are undisclosed. [Reported] ([ITmedia NEWS, 「ミリシタ」開発環境に不正アクセス、最大約50万アカウントの情報漏えい 課金履歴など (2026.12.24)](https://www.itmedia.co.jp/news/article/2612/24/2000004359/))
- Where we looked: ITmedia NEWS.

## 3. Prevention Checkpoints

- **Development environment:** Keep real player data out of development. Use pseudonymized copies when needed.
- **Device identifiers:** Leaked device identifiers can help evade bans and detection, so prepare a way to rotate them.

## References

- ITmedia NEWS, 「ミリシタ」開発環境に不正アクセス、最大約50万アカウントの情報漏えい 課金履歴など (2026.12.24): https://www.itmedia.co.jp/news/article/2612/24/2000004359/

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
