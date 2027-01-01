# [Incident Record] Newsystock (뉴지스탁) (Genport, second breach)

> Summary: All members warned; hashed passwords, login tokens and access logs may have leaked. Outside access to information systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-NEWSYSTOCK-2 |
| Target | Newsystock (뉴지스탁) (Genport, second breach) |
| Category | Domestic |
| Occurred | 12.20–12.21 |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | All members warned; hashed passwords, login tokens and access logs may have leaked |
| Cause | Outside access to information systems; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.20–12.21: Member data was requested through unauthorized access. Whether it was read or leaked is under investigation. [Reported]
- 12.22: The access was confirmed and all services stopped from midnight. All login tokens were revoked and KISA was told. [Reported]
- 12.24: Customers were told of the possible leak. [Reported]
- This is the second breach this year after the phishing case disclosed in July (INC-2026-0711-NEWSYSTOCK). [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([News S, Newsystock halts all services after hack (2026.12.24)](https://news-s.kr/view.html?id=L261224172136e3af))
- Where we looked: News S report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check where the member queries came from, and admin accounts.
- **Login tokens:** Keep them short-lived and ask for re-authentication for automated trading.

## References

- News S, Newsystock halts all services after hack (2026.12.24): https://news-s.kr/view.html?id=L261224172136e3af

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
