# [Incident Record] GFN.am (GeForce NOW Armenia operator, Armenia)

> Summary: Member data of cloud gaming service GeForce NOW Armenia leaked. Breach of the partner operator.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0508-GFN-AM-GEFORCE-NOW |
| Target | GFN.am (GeForce NOW Armenia operator, Armenia) |
| Category | Overseas Game Company |
| Occurred | 3.20~3.26 |
| Disclosed | 5.8 |
| Type | - |
| Damage | Name, email, phone number, date of birth; scale undisclosed |
| Cause | Breach of regional partner operator's infrastructure |
| Impact Scale | - |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Cloud gaming service GeForce NOW: NVIDIA said its own services were not affected and the incident was limited to the systems of its Armenian partner operator (GFN.am) [Official]. The intrusion method has not been disclosed.

## 2. Attack Techniques

- GFN.am confirmed a security incident occurred on March 20–26 and said subscribers who joined after March 9 were not affected. [Official] ([BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08)](https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/))
- Leaked items are name (Google account sign-ups), email, phone number (carrier subscribers), date of birth and username; passwords were not included. [Official] ([BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08)](https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/))
- NVIDIA said services it operates were not affected and the issue was in the systems of a GeForce NOW Alliance partner. [Official] ([BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08)](https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/))
- A post on a hacking forum under the ShinyHunters name offered "millions of records" for USD 100,000, but it appears to be an impersonation. [Claimed] ([BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08)](https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/))

## 3. Prevention Checkpoints

- **Regional publishing/operating partners:** Review, by contract, access control and breach notification deadlines for overseas operators holding member DBs.
- **Member data minimization:** Remove values that are not strictly necessary, such as date of birth and phone number, from the member fields passed to partners.

## References

- BleepingComputer, NVIDIA confirms GeForce NOW data breach affecting Armenian users (2026.05.08): https://www.bleepingcomputer.com/news/security/nvidia-confirms-geforce-now-data-breach-affecting-armenian-users/
- Privacy Guides, Data Breach Roundup (May 8 - 14, 2026) (2026.05.16): https://www.privacyguides.org/news/2026/05/16/data-breach-roundup-may-8-14-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
