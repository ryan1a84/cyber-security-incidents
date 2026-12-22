# [Incident Record] Ministry of Justice (법무부) (Korea Electronic Travel Authorization, K-ETA)

> Summary: Application data of about 12,000 foreign nationals (estimated). Exploitation of a website security vulnerability; the Visa Portal and HiKorea also hit by the same attack.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-MOJ-KETA |
| Target | Ministry of Justice (Korea Electronic Travel Authorization, K-ETA) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.14 |
| Type | Web service vulnerability |
| Damage | Application data of about 12,000 foreign nationals (estimated) |
| Cause | Exploitation of a website security vulnerability; the Visa Portal and HiKorea also hit by the same attack |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Exploitation of a website security vulnerability; estimated leak of application data of about 12,000 foreign nationals
- Leak confirmed around 15:50 on 12.13, announced 12.14 [Official]
- Same type of attack confirmed on the Visa Portal and HiKorea on the same day; whether data leaked is under investigation [Official]
- Rapid response team formed; individual notification, report to the PIPC and request for police investigation planned [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Kyunghyang Shinmun and Asia Economy originals (vulnerability type and path not stated; only adds the response team led by Cha Yong-ho, head of the Immigration Policy Headquarters); search: K-ETA hacking vulnerability HiKorea; search: Visa Portal HiKorea hacking December; Ministry of Justice and immigration notice search results (only notices warning about look-alike sites); search: K-ETA personal data leak cause vulnerability Ministry of Justice investigation; search: K-ETA hacking data leak foreigners December 2026 (English)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the patch level and web vulnerabilities of the K-ETA website. (based on inferred path)
- **Shared platform:** Also check the Visa Portal and HiKorea, attacked on the same day, for the same vulnerability.

## References

- Kyunghyang Shinmun (경향신문), Ministry of Justice electronic travel authorization website hacked (2026.12.14): https://www.khan.co.kr/article/202612142018001/
- Asia Economy (아시아경제), Ministry of Justice electronic travel authorization website for foreigners hacked (2026.12.14): https://view.asiae.co.kr/article/2026121420215739179

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
