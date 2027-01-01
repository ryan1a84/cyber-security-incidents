# [Incident Record] KDDI Web Communications CPI (corporate rental server, Japan)

> Summary: Corporate rental server CPI suffered about 50 minutes of web/FTP outage due to DDoS.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0310-KDDI-WEB-CPI-DDOS |
| Target | KDDI Web Communications CPI (corporate rental server, Japan) |
| Category | Overseas |
| Occurred | 3.10 |
| Disclosed | 3.10 |
| Type | Service outage |
| Damage | About 50 minutes of web/FTP outage on some shared plans |
| Cause | Intermittent DDoS attack |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Availability |
| ATT&CK Initial Access | N/A (DDoS, T1498 Network Denial of Service inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- KDDI Web Communications announced on March 10 that some shared plans of its corporate rental server CPI were hit by a DDoS attack [Official].

## 2. Attack Techniques

- Intermittent DDoS attacks continued for about 50 minutes, from 9:15 to 10:05 a.m. on March 10. [Official] ([ScanNetSecurity, DDoS attack on corporate rental server CPI (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/18/54858.html))
- On some shared plans, web services in general, including web and FTP, became hard to use. [Official] ([ScanNetSecurity, DDoS attack on corporate rental server CPI (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/18/54858.html))

## 3. Prevention Checkpoints

- **DDoS response:** Integrate upstream-line and cloud-based DDoS mitigation services in front of shared hosting.
- **Reduce damage:** Quickly isolate targeted IPs so the impact does not spread to other customers on the same plan.

## References

- ScanNetSecurity, DDoS attack on corporate rental server CPI (2026.3.18): https://scan.netsecurity.ne.jp/article/2026/03/18/54858.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
