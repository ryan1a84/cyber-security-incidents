# [Incident Record] Mazda (마쓰다) (Japan)

> Summary: Parts warehouse management system vulnerability exploited, 692 employee and partner records. No customer data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0319-MAZDA |
| Target | Mazda (Japan) |
| Category | Overseas |
| Occurred | 2025.12 |
| Disclosed | 3.19 |
| Type | Data leak |
| Damage | 692 employee and partner records: ID, name, email |
| Cause | Exploitation of a vulnerability in the Thailand procurement parts warehouse management system |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On March 19, Mazda announced traces of illegal access to a management system used for warehouse operations of parts procured in Thailand [Official].
- It noticed external illegal access in mid-December 2025, and customer data was not in that system [Reported].

## 2. Attack Techniques

- It was reported that the attacker exploited a vulnerability in the warehouse management system. The product name and vulnerability number were not disclosed. [Reported] ([ScanNetSecurity, Unauthorized access to Mazda's Thailand procurement parts warehouse management system via vulnerability exploitation (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/31/54943.html))
- Leaked items are 692 records of user ID, name, email, company name, and partner ID. [Reported] ([BleepingComputer, Mazda discloses security breach exposing employee and partner data (2026.3)](https://www.bleepingcomputer.com/news/security/mazda-discloses-security-breach-exposing-employee-and-partner-data/))
- The company said no malware infection or ransomware has been confirmed so far. [Official] ([BleepingComputer, Mazda discloses security breach exposing employee and partner data (2026.3)](https://www.bleepingcomputer.com/news/security/mazda-discloses-security-breach-exposing-employee-and-partner-data/))

## 3. Prevention Checkpoints

- **Overseas site systems:** Put management systems for overseas procurement and logistics on the headquarters asset inventory as well and manage them on the same patch cycle (based on inferred path).
- **External exposure check:** Regularly scan web systems used by partners for internet exposure and known vulnerabilities.

## References

- ScanNetSecurity, Unauthorized access to Mazda's Thailand procurement parts warehouse management system via vulnerability exploitation (2026.3.31): https://scan.netsecurity.ne.jp/article/2026/03/31/54943.html
- BleepingComputer, Mazda discloses security breach exposing employee and partner data (2026.3.23): https://www.bleepingcomputer.com/news/security/mazda-discloses-security-breach-exposing-employee-and-partner-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
