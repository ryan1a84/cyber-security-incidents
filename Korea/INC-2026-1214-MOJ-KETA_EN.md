# [Incident Record] Ministry of Justice (법무부) (Korea Electronic Travel Authorization K-ETA, Visa Portal, HiKorea)

> Summary: About 398,000 records of foreign nationals (estimated), incl. passport numbers and stay status. Exploitation of a website security vulnerability; the Visa Portal and HiKorea also hit by the same attack.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-MOJ-KETA |
| Target | Ministry of Justice (Korea Electronic Travel Authorization K-ETA, Visa Portal, HiKorea) |
| Category | Domestic |
| Occurred | 12.13 |
| Disclosed | 12.14 |
| Type | Web service vulnerability |
| Damage | About 398,000 records of foreign nationals (estimated), incl. passport numbers and stay status |
| Cause | Exploitation of a website security vulnerability; the Visa Portal and HiKorea also hit by the same attack |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Exploitation of a website security vulnerability; estimated leak of application data of about 12,000 foreign nationals
- Leak confirmed around 15:50 on 12.13, announced 12.14 [Official]
- Same type of attack confirmed on the Visa Portal and HiKorea on the same day; whether data leaked is under investigation [Official]
- Rapid response team formed; individual notification, report to the PIPC and request for police investigation planned [Official]
- 12.29: The ministry estimated about 398,000 records leaked across three sites: Visa Portal about 352,000, HiKorea about 34,000 and K-ETA about 12,000. [Reported]
- K-ETA was attacked on 12.13, Visa Portal and HiKorea on 12.14, and HiKorea again on 12.19. [Reported]
- Names, birth dates, nationality, passport numbers, contacts, stay status and expiry dates are covered. Overlap and headcount are undisclosed. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Kyunghyang Shinmun and Asia Economy originals (vulnerability type and path not stated; only adds the response team led by Cha Yong-ho, head of the Immigration Policy Headquarters); search: K-ETA hacking vulnerability HiKorea; search: Visa Portal HiKorea hacking December; Ministry of Justice and immigration notice search results (only notices warning about look-alike sites); search: K-ETA personal data leak cause vulnerability Ministry of Justice investigation; search: K-ETA hacking data leak foreigners December 2026 (English)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the patch level and web vulnerabilities of the K-ETA website. (based on inferred path)
- **Shared platform:** Also check the Visa Portal and HiKorea, attacked on the same day, for the same vulnerability.

## References

- Kyunghyang Shinmun (경향신문), Ministry of Justice electronic travel authorization website hacked (2026.12.14): https://www.khan.co.kr/article/202612142018001/
- Asia Economy (아시아경제), Ministry of Justice electronic travel authorization website for foreigners hacked (2026.12.14): https://view.asiae.co.kr/article/2026121420215739179
- Daily Secu, estimated 398,000 records leaked from K-ETA, Visa Portal and HiKorea (2026.12.29): https://www.dailysecu.com/news/articleView.html?idxno=210591
- eToday, three immigration sites hacked (2026.12.29): https://www.etoday.co.kr/news/view/2666596

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
