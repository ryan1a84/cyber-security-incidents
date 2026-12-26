# [Incident Record] Nojima (Nojima Mobile members, internal data analysis system, Japan)

> Summary: Up to about 18.48 million records: emails, birth dates, point card numbers. Unauthorized access to an internal data analysis system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-NOJIMA-MOBILE |
| Target | Nojima (Nojima Mobile members, internal data analysis system, Japan) |
| Category | Overseas |
| Occurred | 12.16 detected |
| Disclosed | 12.18 |
| Type | Data leak |
| Damage | Up to about 18.48 million records: emails, birth dates, point card numbers |
| Cause | Unauthorized access to an internal data analysis system, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 16 Nojima detected and blocked third-party access to part of its internal data analysis system, and on December 17 it confirmed that customer and employee data had leaked. [Official]
- Up to about 18.48 million Nojima Mobile member records with emails, birth dates, gender, town-level addresses and point card numbers are affected. Names, phone numbers, card data and login passwords are not. Names, work emails and encrypted passwords of 398 employees also leaked. [Official]
- It involves a different system from the member management breach disclosed in November (about 7.18 million people). [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Nojima notice (PDF) (2026.12)](https://www.nojima.co.jp/wp-content/uploads/2026/12/f18edc97d7e138b81e170d5d83077e63.pdf))
- Where we looked: Nojima notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** After two breaches in two months, check whether accounts or keys from the first incident still work on other systems.
- **Minimize analytics data:** Load only pseudonymized values into analytics systems, not raw emails or card numbers.

## References

- Nojima notice (PDF) (2026.12.18): https://www.nojima.co.jp/wp-content/uploads/2026/12/f18edc97d7e138b81e170d5d83077e63.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
