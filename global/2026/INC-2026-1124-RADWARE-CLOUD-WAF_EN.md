# [Incident Record] Radware (Cloud WAF management API, Israel)

> Summary: Customer contact details; cloud keys some customers used for log delivery. Internal Cloud WAF management API open to the internet without authentication.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-RADWARE-CLOUD-WAF |
| Target | Radware (Cloud WAF management API, Israel) |
| Category | Overseas |
| Occurred | 11.19 |
| Disclosed | 11.24 |
| Type | Data leak |
| Damage | Customer contact details; cloud keys some customers used for log delivery |
| Cause | Internal Cloud WAF management API open to the internet without authentication |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Security vendor Radware notified customers of unauthorized access to its internal Cloud WAF management API [Official].
- Customer contact details, and AWS S3 keys, Azure Blob keys and SFTP credentials used by some AppSec customers for log delivery, were exposed [Official].

## 2. Attack Techniques

- The management API was reachable from the internet without authentication; it was detected about 10 hours after the first unauthorized access on November 19. [Official] ([BleepingComputer, Radware discloses breach exposing customer cloud access keys (2026.11)](https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/))
- The company blocked the source IPs and the API and rotated all internal account credentials. [Official] ([BleepingComputer, Radware discloses breach exposing customer cloud access keys (2026.11)](https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/))
- Some customers said they received AWS alerts that an unfamiliar IP accessed their log buckets. [Reported] ([BleepingComputer, Radware discloses breach exposing customer cloud access keys (2026.11)](https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/))

## 3. Prevention Checkpoints

- **Management APIs:** Block at the deployment stage any internal management API from being exposed externally without authentication and internal network restrictions.
- **Customer keys:** Accept customer cloud keys with write-only, bucket-scoped permissions and store them encrypted.
- **Customer notification:** On exposure, immediately advise on key rotation and the scope of access logs to check.

## References

- BleepingComputer, Radware discloses breach exposing customer cloud access keys (2026.11.24): https://www.bleepingcomputer.com/news/security/radware-discloses-breach-exposing-customer-cloud-access-keys/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
