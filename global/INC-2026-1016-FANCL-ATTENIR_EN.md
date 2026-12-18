# [Incident Record] FANCL and Attenir (cosmetics online stores, Japan)

> Summary: Data of 785,000 FANCL and Attenir online store members leaked. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1016-FANCL-ATTENIR |
| Target | FANCL and Attenir (cosmetics online stores, Japan) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 10.16 |
| Type | Data leak |
| Damage | Names, addresses and dates of birth of 785,000 online store members |
| Cause | Unauthorized access to each company's online store; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Kirin Group cosmetics companies FANCL and Attenir disclosed unauthorized access to their respective online stores on October 16 [Official].
- Emails, names, addresses, phone numbers, dates of birth, customer IDs and membership tiers of 785,496 people — 368,184 at FANCL and 417,312 at Attenir — were leaked [Official].
- Secondary emails and secondary password hashes set by some members were also included [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- The companies only described 'unauthorized access by a third party' and did not disclose the intrusion method. They said there was no other unauthorized access or malware infection. [Reported] ([ASCII.jp, FANCL and Attenir Suffer Data Breach Affecting 780,000 Customers (2026.10.19)](https://ascii.jp/en/elem/000/004/443/4443714/))
- Where we looked: ASCII.jp report summarizing the company announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since both companies were hit, first review vulnerabilities and administrator access in the shared online store platform and components.
- **Password hashes:** Force resets including secondary passwords.

## References

- ASCII.jp, FANCL and Attenir Suffer Data Breach Affecting 780,000 Customers (2026.10.19): https://ascii.jp/en/elem/000/004/443/4443714/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
