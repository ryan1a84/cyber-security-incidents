# [Incident Record] Florida Department of Highway Safety and Motor Vehicles DAVID (USA)

> Summary: Driver and vehicle DB queried and leaked using one police officer's DAVID account. The agency did not disclose the count; the attacker claims over 200,000 records.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0908-FLHSMV-DAVID |
| Target | Florida Department of Highway Safety and Motor Vehicles DAVID (USA) |
| Category | Overseas |
| Occurred | 9.3 |
| Disclosed | 9.8 |
| Type | Data leak |
| Damage | Driver and vehicle DB queried and leaked, scale undisclosed (claimed 200,000+ records) |
| Cause | Account credentials of an outside police officer stolen and used to query the DB |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- DAVID is a driver and vehicle information lookup system run by the Florida Department of Highway Safety and Motor Vehicles (FLHSMV) and also used by outside agencies such as police. Around September 8, ShinyHunters claimed the breach; the agency became aware of it on September 4 and confirmed that a police officer's account credentials were abused [Official].

## 2. Attack Techniques

- The attacker (ShinyHunters) claimed that from September 3 it stepped through DAVID record IDs sequentially and downloaded record pages and images. [Claimed] ([BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9)](https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/))
- FLHSMV said the account credentials of one Plant City Police Department employee had been improperly stored on a personal device and were abused. [Official] ([BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9)](https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/))
- The attacker claimed to have also used DMV employee and FBI agent accounts through a password reset flaw, which conflicts with the agency's account. [Claimed] ([BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9)](https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/))
- The agency did not disclose the number of affected records; the attacker claimed over 200,000 records containing SSNs and license data. [Claimed] ([Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9)](https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/))
- Whether MFA was in place was not disclosed; the agency said it quickly stopped the breach and reported it to the state Attorney General. [Official] ([BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9)](https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/))

## 3. Prevention Checkpoints

- **Outside agency accounts:** Apply MFA and registered-device restrictions to lookup accounts given to outside agencies such as police.
- **Sequential lookup detection:** Block immediately and raise an alert when one account looks up record IDs sequentially in bulk.
- **Password reset:** Check that the reset flow the attacker claimed has no identity verification bypass. (based on inferred path)

## References

- BleepingComputer, Florida confirms DMV database breached via stolen police account (2026.9.11): https://www.bleepingcomputer.com/news/security/florida-confirms-dmv-database-breached-via-stolen-police-account/
- Privacy Guides, Data Breach Roundup (Sep 4 - 10, 2026) (2026.9.11): https://www.privacyguides.org/news/2026/09/11/data-breach-roundup-sep-4-10-2026/
- Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9.18): https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
