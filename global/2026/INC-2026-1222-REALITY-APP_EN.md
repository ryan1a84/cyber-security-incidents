# [Incident Record] REALITY (avatar live streaming app, Japan)

> Summary: Up to 7,000,788 user IDs, 136,517 device identifiers. Server accessed, then re-entered by a new method after blocking, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-REALITY-APP |
| Target | REALITY (avatar live streaming app, Japan) |
| Category | Overseas |
| Occurred | 12.21 |
| Disclosed | 12.22 |
| Type | Data leak |
| Damage | Up to 7,000,788 user IDs, 136,517 device identifiers |
| Cause | Server accessed, then re-entered by a new method after blocking, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The server was accessed twice: from about 2 pm to 7 pm on December 21, and from about 11:30 pm that night to 0:30 am the next day. [Reported]
- Up to 7,000,788 user IDs, 136,517 device identifiers, 44,818 coin purchase records and 11,155 in-app names were viewed or leaked. Passwords are not listed. [Reported]

## 2. Attack Techniques

- After the first intrusion was blocked the attacker returned using a new method, and the company stopped the service for emergency maintenance. [Reported] ([ITmedia, unauthorized access at REALITY, up to 7 million user IDs viewed or leaked (Japanese) (2026.12)](https://www.itmedia.co.jp/news/article/2612/22/2000004282/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([ITmedia, unauthorized access at REALITY, up to 7 million user IDs viewed or leaked (Japanese) (2026.12)](https://www.itmedia.co.jp/news/article/2612/22/2000004282/))
- Where we looked: ITmedia.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Once the cause is known, check authentication and authorization on user lookup APIs first.
- **Re-entry:** Do not stop at the first block. Keep the service down until other paths are checked.

## References

- ITmedia, unauthorized access at REALITY, up to 7 million user IDs viewed or leaked (Japanese) (2026.12.22): https://www.itmedia.co.jp/news/article/2612/22/2000004282/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
