# [Incident Record] Minnesota Department of Human Services MnCHOICES (USA)

> Summary: Records of about 304,000 people viewed. Excessive lookups by a user at a partner healthcare organization.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0116-MINNESOTA-DHS |
| Target | Minnesota Department of Human Services MnCHOICES (USA) |
| Category | Overseas |
| Occurred | 2025.8 |
| Disclosed | 1.16 |
| Type | Data leak |
| Damage | Demographic data of about 304,000 people; detailed data for 1,206 |
| Cause | A user at a partner healthcare organization looked up data beyond the scope of their work |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- In MnCHOICES, the Minnesota Department of Human Services (DHS) long-term care assessment system, a user at a partner healthcare organization viewed records of about 304,000 people beyond the scope needed for their work [Official]. The system operator is FEI Systems.

## 2. Attack Techniques

- MnCHOICES is a system shared by counties, tribal governments and managed care organizations, and is managed by the operator FEI Systems. [Official] ([Minnesota DHS, Details: FEI data breach - January 2026 (2026.1)](https://mn.gov/dhs/data-breach-jan26/breach-details))
- The healthcare organization user had legitimate access to some of the data but viewed more than was 'reasonably necessary' for their work. [Reported] ([StateScoop, Data breach compromised records of 300K people at Minnesota human services department (2026.1)](https://statescoop.com/minnesota-human-services-data-breach/))
- The lookups continued for about a month from late August 2025; FEI detected them on November 18 and notified DHS. [Reported] ([StateScoop, Data breach compromised records of 300K people at Minnesota human services department (2026.1)](https://statescoop.com/minnesota-human-services-data-breach/))
- For 1,206 people, names, dates of birth, addresses, Medicaid IDs and partial Social Security numbers (SSN) were exposed. [Reported] ([StateScoop, Data breach compromised records of 300K people at Minnesota human services department (2026.1)](https://statescoop.com/minnesota-human-services-data-breach/))
- DHS sent notification letters on January 16, 2026 and said the user's access had been cut off. [Official] ([Minnesota DHS, Details: FEI data breach - January 2026 (2026.1)](https://mn.gov/dhs/data-breach-jan26/breach-details))

## 3. Prevention Checkpoints

- **Work-scope permissions:** Narrow external organization users' lookup permissions to the individuals they are responsible for.
- **Lookup volume anomaly detection:** Raise an immediate alert when an account's number of lookups or range of subjects exceeds its normal level.
- **External user review:** Regularly recertify partner organization accounts and revoke them immediately at contract end.

## References

- Minnesota DHS, Details: FEI data breach - January 2026 (2026.1): https://mn.gov/dhs/data-breach-jan26/breach-details
- StateScoop, Data breach compromised records of 300K people at Minnesota human services department (2026.1): https://statescoop.com/minnesota-human-services-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
