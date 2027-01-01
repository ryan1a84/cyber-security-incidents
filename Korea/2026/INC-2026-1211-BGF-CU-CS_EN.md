# [Incident Record] BGF Retail (BGF리테일) (CU Customer Service System)

> Summary: 497 records. External access to the customer service system; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-BGF-CU-CS |
| Target | BGF Retail (CU Customer Service System) |
| Category | Domestic |
| Occurred | Around 12.2 |
| Disclosed | 12.11 |
| Type | Unauthorized access |
| Damage | 497 records |
| Cause | External access to the customer service system; method undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- There was unauthorized external access to the customer service system; on December 4 the company found an unidentified external IP and reported it. It took 6 days to confirm the leak through forensics [Official]. The method and whether system operation was outsourced were not disclosed.

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: MTN, CU customer center hacking damage (2026.12.11); Yonhap News (연합뉴스) republished (koreancenter), occurred in a system separate from member data; Digital Today (디지털투데이) English, BGF Retail customer data leak (2026.12.12); search for 'BGF Retail CU customer center outsourcing cause' — no description of method or outsourcing; only confirmed that the leak is estimated around December 2 and that the system was shut down after the intrusion path was blocked; Herald Economy (헤럴드경제) English 12.11 (forensics by an external security firm, firm name and method not stated); Kooks News (콕스뉴스) 12.12 (forensics ongoing so scope may grow; 316 records leaked only names so individual notification is difficult; method not stated)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths to the CU customer service system and MFA for admin accounts.

## References

- Herald Economy, 497 personal data records leaked from CU customer center (2026.12.11)

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
