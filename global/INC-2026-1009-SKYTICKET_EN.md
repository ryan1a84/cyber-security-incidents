# [Incident Record] Adventure (Flight Booking Skyticket, Japan)

> Summary: 14.64 million Skyticket customer records leaked. Third incident in a month; path undisclosed for this one.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1009-SKYTICKET |
| Target | Adventure (Flight Booking Skyticket, Japan) |
| Category | Overseas |
| Occurred | 10.2 |
| Disclosed | 10.9 |
| Type | Data leak |
| Damage | 14.64 million customer records, of which 4.13 million include password hashes |
| Cause | Unauthorized external access; path undisclosed (separate September case was a business system vulnerability) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Adventure, operator of travel booking service Skyticket, disclosed that about 14.64 million customer records were affected by unauthorized external access on October 2–4 [Official].
- Names (including passport spelling), dates of birth, emails, phone numbers and addresses were included, and about 4.13 million records had login password hashes. It said passport numbers did not leak [Official].
- The same notice also disclosed two separate cases. On September 20, 17,780 records including refund bank accounts were viewed via a business management system vulnerability, and from August 3 to October 1 bus booking completion pages were accessible without login, exposing about 12,000 records [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The intrusion method of the October 2–4 case was not disclosed. [Reported] ([Impress Watch, Information leaks don't stop: Lawson, Skyticket, Daiichikosho and others (2026.10.9)](https://www.watch.impress.co.jp/docs/news/2147072.html))
- The September 20 case was exploitation of a business management system vulnerability, and the bus booking case was an authorization flaw that let completion pages open without login. [Official] ([Impress Watch, Information leaks don't stop: Lawson, Skyticket, Daiichikosho and others (2026.10.9)](https://www.watch.impress.co.jp/docs/news/2147072.html))
- Where we looked: Impress Watch report summarizing the company announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Re-review all externally exposed screens and APIs, including the business management system vulnerability and unauthenticated pages that came to light in the same period.
- **Password hashes:** Switch the hash algorithm to a strong scheme (bcrypt, etc.) and force password resets for affected accounts.

## References

- Impress Watch, Information leaks don't stop: Lawson, Skyticket, Daiichikosho and others (2026.10.9): https://www.watch.impress.co.jp/docs/news/2147072.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
