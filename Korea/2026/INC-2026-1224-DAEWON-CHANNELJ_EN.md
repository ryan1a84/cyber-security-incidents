# [Incident Record] Daewon Entertainment (대원엔터테인먼트) (Channel J website)

> Summary: Members' name, birth date, contact, address and email may have leaked; scale undisclosed. Admin authentication failed during a login change.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-DAEWON-CHANNELJ |
| Target | Daewon Entertainment (대원엔터테인먼트) (Channel J website) |
| Category | Domestic |
| Occurred | 12.21–12.23 |
| Disclosed | 12.24 |
| Type | Admin page exposed by authentication error |
| Damage | Members' name, birth date, contact, address and email may have leaked; scale undisclosed |
| Cause | Admin authentication failed during a login change |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.21 about 13:00 to 12.23 10:00: The admin page was open to outsiders for about 45 hours. [Reported]
- 12.24: The PIPC was told and an apology posted. Whether anyone got in is under investigation. [Reported]
- Closing membership and destroying member data were put off until the investigation ends. [Reported]

## 2. Attack Techniques

- Admin authentication broke during a login change, so the admin page could be entered without it. [Reported] ([Dailysecu, Channel J admin page exposed for 45 hours (2026.12.25)](https://www.dailysecu.com/news/articleView.html?idxno=210493))
- Whether an outsider actually got in is not confirmed. [Reported] ([Dailysecu, Channel J admin page exposed for 45 hours (2026.12.25)](https://www.dailysecu.com/news/articleView.html?idxno=210493))
- Where we looked: Dailysecu report.

## 3. Prevention Checkpoints

- **Admin pages:** Limit source IPs as well as authentication.
- **Login changes:** Right after release, open admin URLs while logged out as a test.

## References

- Dailysecu, Channel J admin page exposed for 45 hours (2026.12.25): https://www.dailysecu.com/news/articleView.html?idxno=210493

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
