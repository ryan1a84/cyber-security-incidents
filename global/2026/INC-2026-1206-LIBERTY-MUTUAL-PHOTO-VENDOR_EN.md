# [Incident Record] Liberty Mutual (Home Insurance Photo Submission Outsourced Processor, USA)

> Summary: Home claim photos, addresses, etc. (165,000 records claimed). Breach of an outside outsourced processor used for claim photo submission; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1206-LIBERTY-MUTUAL-PHOTO-VENDOR |
| Target | Liberty Mutual (Home Insurance Photo Submission Outsourced Processor, USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.6 |
| Type | Data leak |
| Damage | Home claim photos, addresses, etc. (165,000 records claimed) |
| Cause | Breach of an outside outsourced processor used for claim photo submission; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US insurer Liberty Mutual confirmed an incident at an outside outsourced processor used for claim photo submission [Official].
- Extortion group Redwire emailed customers directly to tell them of the leak [Claimed].

## 2. Attack Techniques

- The company said it became aware of 'a situation affecting an outside vendor used for photo submission' and suspended the processor's access. It did not name the processor. [Official] ([BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12)](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/))
- It said the impact is limited to customers who submitted home claim photos through the mobile app and that its own system operations were not affected. [Official] ([BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12)](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/))
- On December 4 (Friday), Redwire emailed customers saying it had posted 165,000 insurance records and 257,000 interior and exterior home photos (47GB) on its leak site. [Claimed] ([BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12)](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/))
- How the processor was breached is undisclosed. Redwire also claimed a leak at University of Rochester Medical Center, raising the question of a common processor. [Reported] ([BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12)](https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/))

## 3. Prevention Checkpoints

- **Photo submission processor:** Minimize the addresses and claim details passed to the claim photo vendor and set retention periods.
- **Direct extortion of customers:** Prepare notice and support procedures in advance, assuming attackers email customers directly.

## References

- BleepingComputer, Liberty Mutual investigates data breach after hackers email customers (2026.12.6): https://www.bleepingcomputer.com/news/security/liberty-mutual-investigates-data-breach-after-hackers-email-customers/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
