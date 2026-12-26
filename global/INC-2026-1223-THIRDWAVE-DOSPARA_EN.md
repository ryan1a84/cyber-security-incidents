# [Incident Record] Thirdwave (Dospara PC shops, Japan)

> Summary: Up to 7,275,328 people possibly leaked, some with bank details. Unauthorized access to own system, traces of viewing, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-THIRDWAVE-DOSPARA |
| Target | Thirdwave (Dospara PC shops, Japan) |
| Category | Overseas |
| Occurred | 12.18-12.19 |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | Up to 7,275,328 people possibly leaked, some with bank details |
| Cause | Unauthorized access to own system, traces of viewing, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The system was breached on December 18 and 19. The company found traces between December 21 and 23, cut the system off and announced it on the 23rd. [Reported]
- It covers members, quote, purchase and trade-in customers from June 2000 to December 19, 2026. Besides names, contacts and birth dates, some records hold bank account details. [Reported]
- Card data, login passwords and ID documents are confirmed not to be affected. [Reported]

## 2. Attack Techniques

- Traces show a third party viewed data managed in the system. It is separate from the Yotpo-related email leak disclosed on December 16. [Reported] ([ITmedia, Dospara breached, 26 years of data on 7.27 million customers may have leaked (2026.12)](https://www.itmedia.co.jp/news/article/2612/24/2000004366/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([ITmedia, Dospara breached, 26 years of data on 7.27 million customers may have leaked (2026.12)](https://www.itmedia.co.jp/news/article/2612/24/2000004366/))
- Where we looked: ITmedia, Security NEXT, innovaTopia.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, review bulk queries on customer lookup screens and APIs first.
- **Retention:** Set a deadline and delete data from finished dealings, such as 26-year-old customers and trade-in bank accounts.

## References

- ITmedia, Dospara breached, 26 years of data on 7.27 million customers may have leaked (2026.12.24): https://www.itmedia.co.jp/news/article/2612/24/2000004366/
- Security NEXT, PC shop customer data may have leaked, Thirdwave (2026.12.25): https://www.security-next.com/194653

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
