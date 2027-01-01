# [Incident Record] Keisei Electric Railway (게이세이전철) (Skyliner seat reservation system, Japan)

> Summary: Up to about 3.37 million records, hashed passwords, dates of birth, nationality, etc. Unauthorized access to seat reservation system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-KEISEI-SKYLINER |
| Target | Keisei Electric Railway (Skyliner seat reservation system, Japan) |
| Category | Overseas |
| Occurred | Late night of 11.11 |
| Disclosed | 11.13 |
| Type | Data leak |
| Damage | Up to about 3.37 million records, hashed passwords, dates of birth, nationality, etc. |
| Cause | Unauthorized access to seat reservation system, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Keisei Electric Railway announced unauthorized access to the Skyliner seat reservation system on November 13 [Official].
- Up to about 3.37 million records of ticketless/e-ticket service users may have leaked [Reported].

## 2. Attack Techniques

- Unauthorized access occurred late at night on November 11, and the possibility that customer data was exfiltrated was confirmed. [Official] ([ScanNetSecurity, Unauthorized access to Keisei Electric Railway seat reservation system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/24/56880.html))
- Possibly leaked items are user ID, hashed password, name (katakana), phone number, email, date of birth, gender, and nationality. [Reported] ([ScanNetSecurity, Unauthorized access to Keisei Electric Railway seat reservation system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/24/56880.html))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity November incident list and articles.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the reservation system's publicly exposed functions and administrator paths.
- **Password hashing:** Check whether the hashing uses salts and a slow hash, and prompt customers to change passwords.

## References

- ScanNetSecurity, Unauthorized access to Keisei Electric Railway seat reservation system (2026.11.24): https://scan.netsecurity.ne.jp/article/2026/11/24/56880.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
