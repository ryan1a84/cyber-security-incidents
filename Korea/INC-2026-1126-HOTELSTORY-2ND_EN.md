# [Incident Record] Hotelstory (호텔스토리) (Lodging booking management / booking engine)

> Summary: Lodging booking information and booking engine members' names, contact details and email addresses; scale undisclosed. External access exploiting a system vulnerability (vulnerability undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-HOTELSTORY-2ND |
| Target | Hotelstory (Lodging booking management / booking engine) |
| Category | Domestic |
| Occurred | 11.22 |
| Disclosed | 11.26 |
| Type | System vulnerability exploitation |
| Damage | Lodging booking information and booking engine members' names, contact details and email addresses; scale undisclosed |
| Cause | External access exploiting a system vulnerability (vulnerability undisclosed) |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.26: There was a first incident in which some property account information was exposed and booking information was looked up abnormally. [Reported]
- 11.22: Additional abnormal external access occurred, exploiting a vulnerability in the Hotelstory system. [Reported]
- 11.23: The leak of lodging booking information (name, mobile phone number or safe number, email or relay email, booking number, booking status, stay information) and booking engine member information (name, phone number, email) was confirmed. [Reported]
- 11.26: The company reportedly explained that the incident occurred in the Hotelstory system, not at booking channels or lodging properties, and announced additional authentication and file encryption for Excel downloads and two-factor authentication for property and booking channel accounts. [Reported]

## 2. Attack Techniques

- Information was leaked through abnormal external access exploiting a vulnerability in the Hotelstory system. The exploited vulnerability was not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Hotelstory hacked again… second customer personal data leak in November after October (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209782))
- This was a re-compromise 27 days after the first incident; whether the two incidents involved the same attacker has not been confirmed. [Reported] ([Dailysecu, [Exclusive] Hotelstory hacked again… second customer personal data leak in November after October (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209782))

## 3. Prevention Checkpoints

- **Booking management system:** Re-check remaining vulnerabilities after the first incident with an external penetration test, and enforce permission checks on lookup and download APIs on the server side. (based on inferred path)
- **Access monitoring:** Set threshold alerts on bulk booking lookups and Excel downloads per account and IP to catch re-compromise early.
- **Data minimization:** Apply input validation and periodic deletion so that sensitive data such as card numbers is not stored in free-text fields like hotel memos.

## References

- Dailysecu, [Exclusive] Hotelstory hacked again… second customer personal data leak in November after October (2026.11.26): https://www.dailysecu.com/news/articleView.html?idxno=209782
- Dailysecu, Hotelstory hack leaks customer booking and card information… signs of property account takeover (2026.10.28): https://www.dailysecu.com/news/articleView.html?idxno=209143

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
