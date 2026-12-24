# [Incident Record] Watcha (왓챠) (OTT, gift purchases and TV login)

> Summary: 1,289 gift records (694 members) and one member's account data. Gift lookup flaw exploited; TV login codes brute-forced.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-WATCHA-GIFT |
| Target | Watcha (왓챠) (OTT, gift purchases and TV login) |
| Category | Domestic |
| Occurred | 12.21 |
| Disclosed | 12.22 |
| Type | Lookup flaw and code brute force |
| Damage | 1,289 gift records (694 members) and one member's account data |
| Cause | Gift lookup flaw exploited; TV login codes brute-forced |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.21: The attack took place. The accounts used were blocked the same day. [Reported]
- 12.22: KISA was told. A notice followed on 12.23. [Reported]
- Gift messages, nicknames and amounts leaked. The company said there were no payments or account changes. [Reported]

## 2. Attack Techniques

- A flaw in the gift lookup function let the attacker read other members' gifts. [Reported] ([Digital Daily, Watcha breached; gift data and a member account leaked (2026.12.24)](https://www.ddaily.co.kr/page/view/2026122410364901185))
- TV login codes were guessed millions of times, opening one member's account. [Reported] ([Digital Daily, Watcha breached; gift data and a member account leaked (2026.12.24)](https://www.ddaily.co.kr/page/view/2026122410364901185))
- Where we looked: Digital Daily, Watcha notice list (title and date only).

## 3. Prevention Checkpoints

- **TV login codes:** Use longer, short-lived codes and limit tries per IP and account.
- **Lookup APIs:** Check on the server that the caller owns the gift record.

## References

- Digital Daily, Watcha breached; gift data and a member account leaked (2026.12.24): https://www.ddaily.co.kr/page/view/2026122410364901185
- Watcha notice list, leak of some members' data and measures (2026.12.23): https://watcha.com/ko/notices

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
