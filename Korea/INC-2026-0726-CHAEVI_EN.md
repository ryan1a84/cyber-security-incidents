# [Incident Record] Chaevi (채비) (EV charging app and member system)

> Summary: About 298,000 member records, including email, partially encrypted names and contact details. External hacking; intrusion path and vulnerability details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0726-CHAEVI |
| Target | Chaevi (EV charging app and member system) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 7.26 |
| Type | External hacking |
| Damage | About 298,000 member records, including email, partially encrypted names and contact details |
| Cause | External hacking; intrusion path and vulnerability details undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 7.23: Chaevi confirmed the member data leak and reported it to the Personal Information Protection Commission (PIPC) and KISA. [Reported]
- 7.26: A website notice announced the leak of about 298,000 records. 165,000 records contained email only; some of the rest included encrypted names and contact details plus gender and date of birth. The company said it does not collect resident registration numbers, card numbers or account numbers. [Official]
- 7.27: Affected users were notified individually and advised to change their passwords, citing a possible password leak. [Reported]

## 2. Attack Techniques

- The company said it blocked the intrusion path and fixed the vulnerability but did not disclose the specific technique or entry point. [Official] ([Boannews (보안뉴스), EV charging platform Chaevi reports leak of about 300,000 personal data records (2026.7.26)](http://www.boannews.com/news/articleView.html?idxno=144842))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Boannews; reports citing the company notice

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review authentication and query scope of the web/app APIs that reach the member DB, and detect signs of abnormal bulk queries.
- **Cause undisclosed:** Given the possible password leak, reset passwords for all members and review the hashing scheme.

## References

- Boannews, EV charging platform Chaevi reports leak of about 300,000 personal data records (2026.7.26): http://www.boannews.com/news/articleView.html?idxno=144842

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
