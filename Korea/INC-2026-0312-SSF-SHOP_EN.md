# [Incident Record] Samsung C&T (삼성물산) (SSF SHOP)

> Summary: Abnormal login attempts targeting about 400,000 accounts. Abnormal login attempts using IDs and passwords leaked elsewhere.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0312-SSF-SHOP |
| Target | Samsung C&T (SSF SHOP) |
| Category | Domestic |
| Occurred | 3.11 |
| Disclosed | 3.12 |
| Type | Credential stuffing |
| Damage | Abnormal login attempts targeting about 400,000 accounts |
| Cause | Abnormal login attempts using IDs and passwords leaked elsewhere |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abnormal login attempts using IDs and passwords leaked elsewhere
- Around 5 p.m. on 3.11, abnormal logins detected by real-time monitoring [Reported]
- Related IPs blocked and accounts locked; on 3.12, affected members notified by text message and reported to KISA [Reported]
- The company said its own review found no personal data leak; no notice on its website [Reported]

## 2. Attack Techniques

- The attacker tried IDs and passwords obtained externally, e.g., from the dark web (credential stuffing). [Reported] ([Insight Korea (인사이트코리아), Samsung C&T SSF SHOP hit by cyberattack (2026.3.12)](https://www.insightkorea.co.kr/news/articleView.html?idxno=242662))
- A company official said about 5% of its roughly 8 million members were targeted. [Reported] ([Herald Corporation (헤럴드경제), Samsung C&T SSF SHOP suffered a cyberattack (2026.3.12)](https://biz.heraldcorp.com/article/10693094))

## 3. Prevention Checkpoints

- **Login attempts:** Automatically block when login failures concentrate by IP or device.
- **Leaked passwords:** Require a change for passwords that match external leak lists.
- **New devices:** Require additional authentication for logins from unseen devices.

## References

- Herald Corporation, Samsung C&T SSF SHOP, with 8 million members, suffered a cyberattack (2026.3.12): https://biz.heraldcorp.com/article/10693094
- Insight Korea, Samsung C&T SSF SHOP hit by cyberattack… no personal data leaked (2026.3.12): https://www.insightkorea.co.kr/news/articleView.html?idxno=242662

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
