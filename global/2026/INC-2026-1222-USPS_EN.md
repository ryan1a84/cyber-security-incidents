# [Incident Record] US Postal Service (USPS, USA)

> Summary: Intrusion confirmed; data types and volume not confirmed. Suspicious activity found in systems, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-USPS |
| Target | US Postal Service (USPS, USA) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.22 |
| Type | Unauthorized access |
| Damage | Intrusion confirmed; data types and volume not confirmed |
| Cause | Suspicious activity found in systems, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- USPS said it found suspicious activity in its systems and investigated and contained a cyberattack. It did not say when the intrusion took place. [Reported]
- It saw no sign of a widespread attack across the enterprise and said systems and holiday deliveries were running. [Reported]
- The extortion group The Cabal claims to hold customer, employee and financial data and posted a sample with commercial mailer records, addresses, staff directories and postage payment records. USPS has not said whether the claim is accurate. [Claimed]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([The Record, USPS contained cyberattack after suspicious activity (2026.12)](https://therecord.media/usps-contained-cyberattack-after-suspicious-activity))
- Where we looked: CyberScoop, The Record.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is known, first check patches on internet-facing business systems and admin account access logs.
- **Watch database exports:** Detect and block table-level bulk exports from customer, staff and billing databases.
- **Separate data:** Keep mailer, staff and payment records under different accounts and networks so one intrusion cannot take them all.

## References

- CyberScoop, USPS confirms cyberattack, The Cabal extortion group claims data theft (2026.12.22): https://cyberscoop.com/usps-confirms-cyberattack-the-cabal-extortion-group-data-theft/
- The Record, USPS contained cyberattack after suspicious activity (2026.12.22): https://therecord.media/usps-contained-cyberattack-after-suspicious-activity

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
