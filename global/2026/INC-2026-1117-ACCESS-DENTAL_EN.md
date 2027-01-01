# [Incident Record] Access Dental Management (Dental Management Support, USA)

> Summary: More than 340,000 people in Texas; Social Security numbers, medical and insurance information. WorldLeaks data theft attack; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1117-ACCESS-DENTAL |
| Target | Access Dental Management (Dental Management Support, USA) |
| Category | Overseas |
| Occurred | Undisclosed (attack claimed 2026.6) |
| Disclosed | 11.17 |
| Type | Ransomware |
| Damage | More than 340,000 people in Texas; Social Security numbers, medical and insurance information |
| Cause | WorldLeaks data theft attack; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Texas dental management support company Access Dental Management reported 341,039 affected people to the state attorney general and sent notification letters [Official].
- Data theft and extortion group WorldLeaks claimed a June attack and theft of patient data [Claimed].

## 2. Attack Techniques

- Leaked items are names, addresses, dates of birth, Social Security numbers, treatment records and health insurance information. [Official] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))
- WorldLeaks said it would publish the data unless a ransom was paid. [Claimed] ([HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11)](https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: HIPAA Journal, Cyber Management Alliance November roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths to the management support system that aggregates treatment data from multiple dental practices.
- **Exfiltration detection:** Raise alerts on large outbound transfers to catch extortion-style theft early.

## References

- HIPAA Journal, Access Dental Management Breach Affects Over 341,000 Individuals (2026.11.20): https://www.hipaajournal.com/access-dental-valley-family-health-care-ochsner-health-data-breach/
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
