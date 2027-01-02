# [Incident Record] ACT Courts and Tribunal (via transcription vendor Epiq, Australia)

> Summary: Court transcripts possibly accessed (mostly 2001–2013); number undisclosed. Transcription vendor's file servers accessed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-ACT-COURTS-EPIQ |
| Target | ACT Courts and Tribunal (via transcription vendor Epiq, Australia) |
| Category | Overseas |
| Occurred | 12.14 (notified) |
| Disclosed | 12.22 |
| Type | Supply chain |
| Damage | Court transcripts possibly accessed (mostly 2001–2013); number undisclosed |
| Cause | Transcription vendor's file servers accessed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.14: The courts were told by the vendor. They posted a notice on 12.22. [Official]
- Mostly transcripts from 2001–2008, 2011 and 2013 are affected. Matters from 2025 on are not. [Official]
- The courts' own systems were not breached. [Official]

## 2. Attack Techniques

- A third party entered the vendor's file servers for Australian transcripts. The method is undisclosed. [Official] ([ACT Courts and Tribunal, Info alert (2026.12.22)](https://www.courts.act.gov.au/about-the-courts/news/actct-info-alert))
- Where we looked: the ACT Courts notice.

## 3. Prevention Checkpoints

- **Transcription vendors:** Transcripts over 20 years old were still on vendor servers. Set a deletion date after delivery.
- **Closed cases:** Mask names in child and sexual offence files sent to vendors.

## References

- ACT Courts and Tribunal, Info alert (2026.12.22): https://www.courts.act.gov.au/about-the-courts/news/actct-info-alert

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
