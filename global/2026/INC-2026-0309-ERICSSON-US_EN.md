# [Incident Record] Ericsson US subsidiary (USA)

> Summary: SSNs, ID documents and card numbers of 15,661 people. The outsourced processor entrusted with personal data was breached.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0309-ERICSSON-US |
| Target | Ericsson US subsidiary (USA) |
| Category | Overseas |
| Occurred | 2025.4.17 |
| Disclosed | 3.9 |
| Type | Data leak |
| Damage | SSNs, ID documents and card numbers of 15,000+ employees and customers |
| Cause | Breach of an outsourced processor storing personal data, method undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Ericsson's US subsidiary (Ericsson Inc.) announced the incident on March 9 through notification letters and a filing with the California Attorney General [Official].
- A service provider (outsourced processor) storing employee and customer personal data was breached in April 2025, affecting 15,661 people according to the Maine filing [Official].
- It took 10 months from detection (2025.4.28) to completing the data review (2026.2.23) [Official].

## 2. Attack Techniques

- The company said some files stored by the outsourced processor may have been accessed and exfiltrated without authorization between April 17 and 22, 2025. [Official] ([BleepingComputer, Ericsson US discloses data breach after service provider hack (2026.3)](https://www.bleepingcomputer.com/news/security/ericsson-us-discloses-data-breach-after-service-provider-hack/))
- Leaked items include names, addresses, SSNs, ID numbers such as driver's licenses and passports, account and card numbers, medical information and dates of birth. [Official] ([BleepingComputer, Ericsson US discloses data breach after service provider hack (2026.3)](https://www.bleepingcomputer.com/news/security/ericsson-us-discloses-data-breach-after-service-provider-hack/))
- The outsourced processor's name and the intrusion method were not disclosed, and no group has claimed responsibility. [Reported] ([BleepingComputer, Ericsson US discloses data breach after service provider hack (2026.3)](https://www.bleepingcomputer.com/news/security/ericsson-us-discloses-data-breach-after-service-provider-hack/))

## 3. Prevention Checkpoints

- **Data held by outsourced processors:** Reduce personal data passed to outsourced processors to items strictly needed for the work, and fix the retention period in the contract.
- **Outsourced processor incident notification:** Contractually require the outsourced processor to notify within a set deadline once it learns of a breach, and conduct impact scope analysis together.
- **Notification delay:** In a case that took 10 months from detection to notification, prepare an inventory of data held by outsourced processors in advance to shorten impact analysis.

## References

- BleepingComputer, Ericsson US discloses data breach after service provider hack (2026.3.9): https://www.bleepingcomputer.com/news/security/ericsson-us-discloses-data-breach-after-service-provider-hack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
