# [Incident Record] SoFi Hong Kong securities subsidiary (Hong Kong)

> Summary: Unauthorized access to securities subsidiary's customer DB. Via a vendor; vendor name and scale undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0608-SOFI-HONG-KONG |
| Target | SoFi Hong Kong securities subsidiary (Hong Kong) |
| Category | Overseas |
| Occurred | 4.30 |
| Disclosed | 6.8 |
| Type | Data leak |
| Damage | Unauthorized access to securities customer DB, scale undisclosed |
| Cause | DB access via a vendor, method undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- There was unauthorized access via a vendor to the customer DB of US fintech SoFi's Hong Kong securities subsidiary (SoFi Securities (Hong Kong) Limited) [Official].
- It was discovered on April 30, but the leaked items and number of affected customers had not been determined by June [Official].
- It advised customers to change passwords and use two-factor authentication, and said it would perform additional identity verification for support inquiries and account changes [Official].

## 2. Attack Techniques

- SoFi told customers by email that there was unauthorized access to the Hong Kong subsidiary's DB "through one of its vendors". [Official] ([BleepingComputer, SoFi confirms third-party data breach at Hong Kong subsidiary (2026.6)](https://www.bleepingcomputer.com/news/security/sofi-confirms-third-party-data-breach-at-hong-kong-subsidiary/))
- It did not disclose the vendor's name, leaked items, or number of affected customers. [Reported] ([BleepingComputer, SoFi confirms third-party data breach at Hong Kong subsidiary (2026.6)](https://www.bleepingcomputer.com/news/security/sofi-confirms-third-party-data-breach-at-hong-kong-subsidiary/))
- The intrusion method and vulnerability type on the vendor side are undisclosed.
- Where we looked: BleepingComputer, SC Media summary search results.

## 3. Prevention Checkpoints

- **Vendor DB access:** Maintain an inventory of the accounts and paths vendors use to connect to the customer DB, and restrict them by business hours and IP.
- **From detection to notification:** It took over a month from discovery (4.30) to customer notification. Put a deadline for determining the scope of impact into the vendor contract.
- **Preparing for account takeover:** After a leak, immediately add extra identity verification to account change and withdrawal requests.

## References

- BleepingComputer, SoFi confirms third-party data breach at Hong Kong subsidiary (2026.6.8): https://www.bleepingcomputer.com/news/security/sofi-confirms-third-party-data-breach-at-hong-kong-subsidiary/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
