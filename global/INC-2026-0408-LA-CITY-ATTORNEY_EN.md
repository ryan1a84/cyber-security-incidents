# [Incident Record] Los Angeles City Attorney's Office (LAPD documents, USA)

> Summary: 7.7TB of LAPD personnel, internal investigation and evidence documents leaked. Unauthorized access to a third-party tool.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0408-LA-CITY-ATTORNEY |
| Target | Los Angeles City Attorney's Office (LAPD documents, USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.8 |
| Type | Data leak |
| Damage | 7.7TB / 337,000 files of LAPD documents leaked |
| Cause | Unauthorized access to a third-party tool |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- A third-party tool used by the Los Angeles City Attorney's Office was breached, and LAPD officers' personnel files, internal investigation records and discovery documents were leaked in bulk [Official/Reported]. The data extortion group World Leaks published them and then took them down [Reported].

## 2. Attack Techniques

- A spokesperson for the City Attorney's Office said there was unauthorized access to a 'third-party tool' and did not disclose the tool's name. [Official] ([TechCrunch, Hackers steal and leak sensitive LAPD police documents (2026.4.8)](https://techcrunch.com/2026/04/08/hackers-steal-and-leak-sensitive-lapd-police-documents/))
- LAPD said it was not its own systems but the City Attorney's Office's digital storage system that was breached. [Official] ([TechCrunch, Hackers steal and leak sensitive LAPD police documents (2026.4.8)](https://techcrunch.com/2026/04/08/hackers-steal-and-leak-sensitive-lapd-police-documents/))
- 7.7TB, about 337,000 files, were leaked and may contain witness names and medical information from original complaints. [Reported] ([TechCrunch, Hackers steal and leak sensitive LAPD police documents (2026.4.8)](https://techcrunch.com/2026/04/08/hackers-steal-and-leak-sensitive-lapd-police-documents/))
- World Leaks (successor to Hunters International) was named as the perpetrator. [Reported] ([Privacy Guides, Data Breach Roundup (Apr 3 - 9, 2026) (2026.4.12)](https://www.privacyguides.org/news/2026/04/12/data-breach-roundup-apr-3-9-2026/))

## 3. Prevention Checkpoints

- **External document tools:** Apply two-step authentication and access IP restrictions to accounts of third-party storage/sharing tools where case documents are uploaded. (based on inferred path)
- **Bulk exfiltration:** Detect bulk downloads from document repositories, and delete sensitive documents past their retention period.

## References

- TechCrunch, Hackers steal and leak sensitive LAPD police documents (2026.4.8): https://techcrunch.com/2026/04/08/hackers-steal-and-leak-sensitive-lapd-police-documents/
- Privacy Guides, Data Breach Roundup (Apr 3 - 9, 2026) (2026.4.12): https://www.privacyguides.org/news/2026/04/12/data-breach-roundup-apr-3-9-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
