# [Incident Record] Homeplus (홈플러스) (internal information system)

> Summary: Name, birth date, mobile, hashed ID and encrypted password of about 8,700 current employees. Outside attacker accessed an internal system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1220-HOMEPLUS |
| Target | Homeplus (홈플러스) (internal information system) |
| Category | Domestic |
| Occurred | 12.20 |
| Disclosed | 12.20 |
| Type | Unauthorized access |
| Damage | Name, birth date, mobile, hashed ID and encrypted password of about 8,700 current employees |
| Cause | Outside attacker accessed an internal system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.20: The breach occurred about 4:30 p.m.; it was noticed and reported to authorities the same day. [Reported]
- 12.23: Employees were told by text message. No customer data leak was confirmed. [Reported]
- The company blocked overseas IPs and tightened access. Some outlets give about 8,600 people. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Daejon Ilbo, Homeplus leak affects about 8,700 employees (2026.12.23)](https://www.daejonilbo.com/news/articleView.html?idxno=2322944))
- Where we looked: Daejon Ilbo, Newscj.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check outside access routes and admin accounts of internal systems first.
- **Employee passwords:** Reset all internal passwords and turn on MFA.

## References

- Daejon Ilbo, Homeplus leak affects about 8,700 employees (2026.12.23): https://www.daejonilbo.com/news/articleView.html?idxno=2322944
- Newscj, Homeplus employee data leaked; about 8,600 people (2026.12.23): https://www.newscj.com/news/articleView.html?idxno=3460102

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
