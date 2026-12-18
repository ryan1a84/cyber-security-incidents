# [Incident Record] Jungsang JLS (정상제이엘에스) (Jungsang Language Institute member system)

> Summary: About 260,000 records, contact info, address, encrypted passwords. Member data leaked through abnormal bulk access from outside (path undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0821-JUNGSANG-JLS |
| Target | Jungsang JLS (Jungsang Language Institute member system) |
| Category | Domestic |
| Occurred | 8.17 |
| Disclosed | 8.21 |
| Type | External bulk access |
| Damage | About 260,000 records, contact info, address, encrypted passwords |
| Cause | Member data leaked through abnormal bulk access from outside (path undisclosed) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.17: Jungsang Language Institute (정상어학원) detected abnormal bulk access from outside. [Reported]
- 8.18: Detailed analysis confirmed a member data leak; reported to KISA and PIPC the same day (about 260,000 records reported). [Reported]
- 8.21: Posted a leak notice and apology on the homepage, notified members by text, and advised password changes. Items are name, date of birth, phone number, email, address, school, grade, ID, encrypted password. [Official]

## 2. Attack Techniques

- Abnormal bulk access from outside was detected on 8.17; the article did not disclose the intrusion path beyond that. [Reported] ([Money Today Network (머니투데이방송), Jungsang Language Institute leaks 260,000 personal data records… encrypted passwords taken too (2026.8.21)](https://news.mtn.co.kr/news-detail/2026082116454688156))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Money Today Network; MBN (could not read due to site block); institute notice (not found via search)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until it is confirmed which path (lookup API, login, admin function) the bulk access came through, first check authorization checks and per-account request rate limits on member data lookup functions.
- **Cause undisclosed:** Since student and guardian data is mixed in, carry out a bulk password reset and review of the hash algorithm (including salt).

## References

- Money Today Network, Jungsang Language Institute leaks 260,000 personal data records… encrypted passwords taken too (2026.8.21): https://news.mtn.co.kr/news-detail/2026082116454688156

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
