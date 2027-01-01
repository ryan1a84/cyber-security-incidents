# [Incident Record] Heights Finance (consumer lending, USA)

> Summary: SSNs, bank accounts and driver's license numbers of 730,000 people leaked. Breach of a cloud platform run by an outside vendor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0814-HEIGHTS-FINANCE |
| Target | Heights Finance (consumer lending, USA) |
| Category | Overseas |
| Occurred | 2026.5 |
| Disclosed | 8.14 |
| Type | Data leak |
| Damage | SSNs, bank accounts and driver's license numbers of 730,000 people leaked |
| Cause | Breach of a cloud platform run by an outside vendor |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- South Carolina consumer lender Heights Finance reported a leak of 734,828 people's data to Texas regulators [Official]. The path was an external cloud platform breached in May.

## 2. Attack Techniques

- The attacker accessed a third-party-hosted cloud platform that stored some customer data, and the company discovered it on May 7. [Official] ([The Record, Nearly 750k had financial info, SSNs leaked in South Carolina loan company breach (2026.08)](https://therecord.media/financial-info-leak-debt-consolidator))
- Leaked items are addresses, account numbers, routing numbers, SSNs, taxpayer numbers, driver's license/state ID numbers and information shared during consultations. [Official] ([The Record, Nearly 750k had financial info, SSNs leaked in South Carolina loan company breach (2026.08)](https://therecord.media/financial-info-leak-debt-consolidator))
- How the cloud platform was accessed was not disclosed. [Reported] ([The Record, Nearly 750k had financial info, SSNs leaked in South Carolina loan company breach (2026.08)](https://therecord.media/financial-info-leak-debt-consolidator))

## 3. Prevention Checkpoints

- **External cloud platform:** Apply MFA and IP restrictions to outsourced platform accounts and have the company receive access logs directly.
- **Data reduction:** Mask SSN and account data mixed into consultation records and set a retention period.
- **Notification:** Put incident notification terms for outsourced processors into contracts to shorten the time from discovery (5.7) to reporting (August).

## References

- The Record, Nearly 750k had financial info, SSNs leaked in South Carolina loan company breach (2026.08.17): https://therecord.media/financial-info-leak-debt-consolidator

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
