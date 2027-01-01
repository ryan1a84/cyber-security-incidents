# [Incident Record] Taito City Library (WebOPAC catalog, Tokyo, Japan)

> Summary: Up to 1,456 users: names, addresses, contacts, loans and reading records. Mass password guessing against library card numbers.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-TAITO-LIBRARY-WEBOPAC |
| Target | Taito City Library (WebOPAC catalog, Tokyo, Japan) |
| Category | Overseas |
| Occurred | 12.20~12.21 |
| Disclosed | 12.25 |
| Type | Brute force |
| Damage | Up to 1,456 users: names, addresses, contacts, loans and reading records |
| Cause | Mass password guessing against library card numbers |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.20 about 02:00 to 12.21 about 08:23: Mass login attempts came in and some accounts were opened. [Official]
- 12.25: Passwords of the 1,456 users were deleted and the case disclosed. No misuse is confirmed. [Official]

## 2. Attack Techniques

- The attacker repeatedly tried passwords for card numbers and viewed user pages. [Official] ([Taito City, notice on the WebOPAC unauthorized access (2026.12.25)](https://www.city.taito.lg.jp/library/news/lib_news/kyoutsu/2026fuseiakusesu.html))
- Where we looked: Taito City notice.

## 3. Prevention Checkpoints

- **Login:** Limit attempts per card number and IP, and retire short numeric passwords.
- **Reading records:** Require a second check before showing them.

## References

- Taito City, notice on the WebOPAC unauthorized access (2026.12.25): https://www.city.taito.lg.jp/library/news/lib_news/kyoutsu/2026fuseiakusesu.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
