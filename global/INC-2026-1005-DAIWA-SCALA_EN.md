# [Incident Record] Daiwa Securities (outsourced processor Scala Communications, Japan)

> Summary: Personal data of about 110,000 customers. Unauthorized access to the server of the inquiry management outsourced processor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1005-DAIWA-SCALA |
| Target | Daiwa Securities (outsourced processor Scala Communications, Japan) |
| Category | Overseas |
| Occurred | 10.2 |
| Disclosed | 10.5 |
| Type | Supply chain |
| Damage | Personal data of about 110,000 customers |
| Cause | Unauthorized access to the server of the inquiry management outsourced processor |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- There was unauthorized access to the server of inquiry management outsourced processor Scala Communications from 8:33 p.m. on October 2 to 8:01 a.m. the next morning [Official].
- Daiwa Securities received the report on October 3 and disclosed it on October 5. Personal data of about 110,000 customers may have been leaked [Official].

## 2. Attack Techniques

- The breach occurred on the outsourced processor's server, not at Daiwa Securities. [Official] ([ScanNetSecurity, Unauthorized access to Scala Communications; personal data of about 110,000 Daiwa Securities customers may also have been leaked (2026.10.27)](https://scan.netsecurity.ne.jp/article/2026/10/27/56573.html))
- The method of intrusion into the outsourced processor's server and the vulnerability type are undisclosed. [Reported] ([ScanNetSecurity, Unauthorized access to Scala Communications; personal data of about 110,000 Daiwa Securities customers may also have been leaked (2026.10.27)](https://scan.netsecurity.ne.jp/article/2026/10/27/56573.html))
- Where we looked: ScanNetSecurity report (based on the Daiwa Securities announcement).

## 3. Prevention Checkpoints

- **Minimize outsourced data:** Reduce to a minimum the customer data items passed to the inquiry management outsourced processor. (based on inferred path)
- **Outsourced processor inspection:** Include the external access paths and patch status of the outsourced processor's servers in regular inspection items.

## References

- ScanNetSecurity, Unauthorized access to Scala Communications; personal data of about 110,000 Daiwa Securities customers may also have been leaked (2026.10.27): https://scan.netsecurity.ne.jp/article/2026/10/27/56573.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
