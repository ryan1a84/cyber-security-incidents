# [Incident Record] Dong-A University (동아대학교) (library e-book system)

> Summary: Personal data of some users; scale and fields undisclosed (notice). External hacking of the e-book system, intrusion path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-DONGA-UNIV-EBOOK |
| Target | Dong-A University (library e-book system) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.26 |
| Type | External hacking |
| Damage | Personal data of some users; scale and fields undisclosed (notice) |
| Cause | External hacking of the e-book system, intrusion path under investigation |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.20: The library suspended its e-book service. [Official]
- 11.26: The library announced and apologized that it had confirmed a leak of some users' personal data due to an external hacking attack on the e-book system. [Official]
- 11.26: It said the relevant university departments and the e-book service vendor were analyzing the cause and conducting a security review, and that the resumption schedule would be announced later. [Official]

## 2. Attack Techniques

- Beyond the fact that the library e-book system suffered an external hacking attack, the intrusion path and vulnerability were not disclosed. [Official] ([Dong-A University Library, Notice and apology regarding e-book service personal data leak (2026.11.26)](https://library.donga.ac.kr/community/?pid=38806&ks=))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dong-A University library notice; KNN and Byline articles on university hacking; web search (the Minju Shinmun report was not found)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review admin access paths and the scope of user DB integration for library-linked systems run by outside vendors, such as e-books, and obtain the vendor's review results to close the same path.
- **Cause undisclosed:** Minimize the user data, such as student numbers and access logs, handed to the vendor system, and keep separate logs of bulk queries.

## References

- Dong-A University Library, Notice and apology regarding e-book service personal data leak (2026.11.26): https://library.donga.ac.kr/community/?pid=38806&ks=

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
