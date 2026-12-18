# [Incident Record] UK Visa Portal (UK visa application agency site, UK)

> Summary: Over 100,000 passports and selfies of UK visa applicants exposed. Public storage plus a backend bug.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0526-UK-VISA-PORTAL |
| Target | UK Visa Portal (UK visa application agency site, UK) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 5.26 |
| Type | Data exposure |
| Damage | Over 100,000 documents such as passports and selfies exposed |
| Cause | Bug exposing the S3 bucket file listing |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- It became known through a TechCrunch report on May 26 that a UK visa application agency site unrelated to the government had exposed applicants' passports and selfies [Reported]. The operator claims to be based in the UAE, but this has not been confirmed [Reported].

## 2. Attack Techniques

- The data was in an Amazon storage bucket, and anyone who knew a file's address could open it. [Reported] ([TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26)](https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/))
- The reporter said a website backend bug also made the bucket's file listing visible. [Reported] ([TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26)](https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/))
- Over 100,000 documents were exposed, and many photos contained location data precise enough to reveal home addresses. [Reported] ([TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26)](https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/))
- The company had no vulnerability reporting channel; it closed the exposure overnight after the report but responded only through lawyers and a PR agency. [Reported] ([TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26)](https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/))

## 3. Prevention Checkpoints

- **ID file storage:** Make object URLs unguessable and serve them only via signed, short-lived URLs.
- **Uploaded photos:** Strip EXIF location data when ID documents and selfies are uploaded.
- **Reporting channel:** Publish a vulnerability reporting path such as security.txt.

## References

- TechCrunch, UK visa portal spilled thousands of applicants' passports and selfies online (2026.05.26): https://techcrunch.com/2026/05/26/uk-visa-portal-spilled-thousands-of-applicants-passports-and-selfies-online-and-hasnt-fixed-the-leak/
- Privacy Guides, Data Breach Roundup (May 22 - 28, 2026) (2026.05.29): https://www.privacyguides.org/news/2026/05/29/data-breach-roundup-may-22-28-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
