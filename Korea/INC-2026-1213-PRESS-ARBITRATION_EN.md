# [Incident Record] Press Arbitration Commission (언론중재위원회)

> Summary: Scale undisclosed, ID card copies possibly exposed. Intrusion via an OS vulnerability followed by DB queries; about 40 hours until detection.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1213-PRESS-ARBITRATION |
| Target | Press Arbitration Commission |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.13 |
| Type | Server vulnerability |
| Damage | Scale undisclosed, ID card copies possibly exposed |
| Cause | Intrusion via an OS vulnerability followed by DB queries; about 40 hours until detection |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- The electronic application system server was breached via a server OS vulnerability; a malicious program was run and the DB queried [Official].
- December 10, 01:22: intrusion; detected about 40 hours later at 17:38 on December 11.
- For applications from 2026 onward, copies of ID cards and passports were on the same server. The practice of piling up supporting document copies in complaint systems makes the damage worse [Inferred].

## 2. Attack Techniques

- On December 11, the compromised account and the attacking IP range were blocked. [Official] ([alryujo (알류조) blog, Summary of the Press Arbitration Commission electronic application system breach (2026.12)](https://www.alryujo.com/924))
- Malicious files on the server were isolated and a security patch was applied for the vulnerability. [Official] ([alryujo blog, Summary of the Press Arbitration Commission electronic application system breach (2026.12)](https://www.alryujo.com/924))
- The type and CVE of the OS vulnerability exploited, and the detection path, were not disclosed. [Official] ([alryujo blog, Summary of the Press Arbitration Commission electronic application system breach (2026.12)](https://www.alryujo.com/924))
- The commission said no actual external leak had been confirmed. [Official] ([alryujo blog, Summary of the Press Arbitration Commission electronic application system breach (2026.12)](https://www.alryujo.com/924))
- The blog author infers that the 40-hour gap was due to gaps in OS patching and EDR. [Inferred] ([alryujo blog, Summary of the Press Arbitration Commission electronic application system breach (2026.12)](https://www.alryujo.com/924))

## 3. Prevention Checkpoints

- **Electronic application server:** Apply OS security patches to the electronic application system server as soon as they are released. (based on inferred path)
- **Abnormal server execution:** Alert immediately on unfamiliar program execution and bulk DB queries.
- **ID card copies:** Keep ID card and passport copies in storage separate from the application server.

## References

- alryujo.com, Press Arbitration Commission electronic application system breach (2026.12): https://www.alryujo.com/924

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
