# [Incident Record] Reqrea (hotel check-in system tabiq, Japan)

> Summary: Over 1 million hotel guests' passports, driver's licenses and selfies exposed. S3 bucket set to public.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0515-REQREA-TABIQ |
| Target | Reqrea (hotel check-in system tabiq, Japan) |
| Category | Overseas |
| Occurred | Accumulated since early 2020 |
| Disclosed | 5.15 |
| Type | Data exposure |
| Damage | Over 1 million passports, driver's licenses and face photos made public |
| Cause | AWS S3 bucket set to public |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A TechCrunch report on May 15 revealed that the storage of tabiq, a facial recognition check-in system used by several Japanese hotels, had been open without a password [Reported]. A single system vendor's mistake exposed the ID documents of guests at several hotels [Inferred].

## 2. Attack Techniques

- Reqrea's Amazon S3 bucket was set to public, so anyone who knew the bucket name (tabiq) could view it in a browser. [Reported] ([TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15)](https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/))
- Over 1 million passports, driver's licenses and selfie verification photos had accumulated since early 2020. [Reported] ([TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15)](https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/))
- It was also indexed by GrayHatWarfare, a search engine for public cloud storage. [Reported] ([TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15)](https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/))
- The company said it did not know how the bucket became public, and locked it after being contacted. [Reported] ([TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15)](https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/))

## 3. Prevention Checkpoints

- **Cloud storage:** Turn on account-level public access blocking and automatically check for public buckets daily.
- **ID document copies:** Delete ID documents and face photos after the legal retention period once check-in verification is done.

## References

- TechCrunch, A hotel check-in system left a million passports and driver's licenses open for anyone to see (2026.05.15): https://techcrunch.com/2026/05/15/a-hotel-check-in-system-left-a-million-passports-and-drivers-licenses-open-for-anyone-to-see/
- Privacy Guides, Data Breach Roundup (May 15 - 21, 2026) (2026.05.22): https://www.privacyguides.org/news/2026/05/22/data-breach-roundup-may-15-21-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
