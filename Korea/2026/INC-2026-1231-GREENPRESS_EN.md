# [Incident Record] Green Press (도서출판 그린) (textbook publisher, website admin page)

> Summary: Member IDs, names, schools, contacts; client data and some transactions; scale undisclosed. Website admin page and company email entered without permission.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-GREENPRESS |
| Target | Green Press (도서출판 그린) (textbook publisher, website admin page) |
| Category | Domestic |
| Occurred | 12.26 |
| Disclosed | 12.31 |
| Type | Admin account takeover |
| Damage | Member IDs, names, schools, contacts; client data and some transactions; scale undisclosed |
| Cause | Website admin page and company email entered without permission |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.26 14:09–18:01: Member and client data were viewed in the admin page. Company email was entered the same day. [Reported]
- 12.29: The publisher found out. It admitted storing passwords unencrypted. [Reported]
- Whether passwords were viewed is unconfirmed. The member website was shut down. [Reported]

## 2. Attack Techniques

- How the admin page was entered is undisclosed. The IP was blocked and passwords changed. [Reported] ([Naeoe Economic TV, Green Press leaks member and client data (2027.1.2)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030090))
- Admin page and email were entered on the same day, so account misuse is assumed. [Inferred] ([Naeoe Economic TV, Green Press leaks member and client data (2027.1.2)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030090))
- Where we looked: Naeoe Economic TV, a tracking site.

## 3. Prevention Checkpoints

- **Admin page:** Close it to the internet, add MFA, and never share its password with email. (based on inferred path)
- **Password storage:** Switch to one-way hashing and delete the plain-text values.

## References

- Naeoe Economic TV, Green Press leaks member and client data (2027.1.2): https://www.nbntv.co.kr/news/articleView.html?idxno=4030090

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
