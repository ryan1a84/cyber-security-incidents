# [Incident Record] NYC Health + Hospitals (New York City public hospitals, US)

> Summary: Medical data, national-ID-grade identifiers and fingerprints of over 1.8 million people leaked. Via a vendor/partner breach.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0518-NYC-HEALTH-HOSPITALS |
| Target | NYC Health + Hospitals (New York City public hospitals, US) |
| Category | Overseas |
| Occurred | 2025.11~2.2 (detected 2.2) |
| Disclosed | 5.18 |
| Type | Data leak |
| Damage | Medical, ID document and fingerprint data of over 1.8 million people |
| Cause | Via an external vendor/partner breach |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- New York City's public healthcare system NYC Health + Hospitals reported a leak of data of at least 1.8 million people to the US Department of Health and Human Services (HHS), which became known through a May 18 report [Reported]. It said the cause was a breach at an unnamed external vendor/partner [Official].

## 2. Attack Techniques

- It detected the attack on February 2; the attacker had access from November 2025 to February 2026 and copied files. [Official] ([TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18)](https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/))
- The breach occurred via an unnamed external vendor/partner. [Official] ([TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18)](https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/))
- Leaked items are insurance, diagnoses, prescriptions, tests, imaging, billing information, Social Security numbers, passports, driver's licenses, fingerprint and palm data, and precise location data. [Official] ([TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18)](https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/))
- It did not explain why it kept biometric data. [Reported] ([TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18)](https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/))

## 3. Prevention Checkpoints

- **Vendor/partner access:** Grant vendor accounts that reach hospital systems a defined period and scope, and have the hospital review access logs directly.
- **Long dwell-time detection:** Set alerts based on exfiltration volume so that bulk file copying by a vendor account is not missed for over three months.
- **Biometric data:** Avoid storing raw fingerprint and palm data, which cannot be changed, and keep it only where needed.

## References

- TechCrunch, NYC Health + Hospitals says hackers stole medical data and fingerprints (2026.05.18): https://techcrunch.com/2026/05/18/nyc-health-and-hospitals-says-hackers-stole-medical-data-and-fingerprints-during-breach-affecting-at-least-1-8-million-people/
- Privacy Guides, Data Breach Roundup (May 15 - 21, 2026) (2026.05.22): https://www.privacyguides.org/news/2026/05/22/data-breach-roundup-may-15-21-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
