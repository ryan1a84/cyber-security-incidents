# [Incident Record] Actoz Soft (액토즈소프트) (Final Fantasy XIV, via mail vendor Cheoum Soft)

> Summary: Players' emails and account names possibly leaked; leak and scale under investigation. Illegal access to the mail vendor's system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-ACTOZ-FF14 |
| Target | Actoz Soft (액토즈소프트) (Final Fantasy XIV, via mail vendor Cheoum Soft) |
| Category | Domestic Game |
| Occurred | 12.25 |
| Disclosed | 12.31 |
| Type | Supply chain (vendor) |
| Damage | Players' emails and account names possibly leaked; leak and scale under investigation |
| Cause | Illegal access to the mail vendor's system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.25 01:00–01:36: Cheoum Soft's mail system MyMailer was illegally accessed. [Reported]
- 12.28 16:19: Actoz Soft learned of it, three days later. [Reported]
- 12.31 10:50: A notice was posted on the game site. The server was isolated and mailing paused. [Reported]
- Reported 2027.1.1: The Korea Organ Donor Program (사랑의장기기증운동본부), a client of the same vendor, also warned that member names, emails and member numbers may have leaked. It is under investigation. [Reported]

## 2. Attack Techniques

- How the vendor's system was entered is undisclosed. [Reported] ([Naeoe Economic TV, possible FFXIV player data leak at Actoz Soft (2026.12.31)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030066))
- Where we looked: Naeoe Economic TV, a tracking site. The game notice did not open.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Have the mail vendor delete player lists after sending and confirm it.
- **Game accounts:** Emails paired with account names make phishing and credential stuffing easier. Promote OTP and limit login attempts.
- **Other clients:** Ask the vendor for list download logs from the early hours of 12.25.

## References

- Naeoe Economic TV, possible FFXIV player data leak at Actoz Soft (2026.12.31): https://www.nbntv.co.kr/news/articleView.html?idxno=4030066
- Naeoe Economic TV, organ donation charity warns of possible leak (2027.1.1): https://www.nbntv.co.kr/news/articleView.html?idxno=4030082

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
