# [Incident Record] Yoro Town Library (library system, via Libnet, Gifu, Japan)

> Summary: 17,319 user records: names, birth dates, addresses, contacts, passwords. Unauthorized access to the library system vendor; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-YORO-LIBRARY-LIBNET |
| Target | Yoro Town Library (library system, via Libnet, Gifu, Japan) |
| Category | Overseas |
| Occurred | 12.12 |
| Disclosed | 12.25 |
| Type | Supply chain |
| Damage | 17,319 user records: names, birth dates, addresses, contacts, passwords |
| Cause | Unauthorized access to the library system vendor; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.12: Unauthorized access took place. An odd display on the search site revealed it on 12.22. [Reported]
- The system was stopped on 12.23 and the case disclosed on 12.25. Past users are included. [Reported]
- Staff login IDs and passwords and admin passwords also leaked. [Reported]

## 2. Attack Techniques

- The method and flaw type are undisclosed. No other library is confirmed as affected. [Reported] ([@SOHO, Yoro Town Library leak summary (2026.12.26, citing the town and Libnet)](https://atsoho.com/blog/yoro-town-library-libnet-data-breach))
- Where we looked: @SOHO, Gifu Shimbun (paywalled, opening only). The Libnet notice was not read.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Libraries on the same system should change admin passwords first.
- **Past users:** Delete users inactive for years.

## References

- @SOHO, Yoro Town Library leak summary (2026.12.26, citing the town and Libnet): https://atsoho.com/blog/yoro-town-library-libnet-data-breach
- Gifu Shimbun, 17,000 records leaked at Yoro library (2026.12.26): https://www.gifu-np.co.jp/articles/-/825422

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
