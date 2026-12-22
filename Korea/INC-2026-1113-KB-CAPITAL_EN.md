# [Incident Record] KB Capital (KB캐피탈) (vehicle lease asset management system)

> Summary: 1,811 people; customer addresses, vehicle numbers, employee account data. Bulk anomalous queries from a domestic IP, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-KB-CAPITAL |
| Target | KB Capital (vehicle lease asset management system) |
| Category | Domestic |
| Occurred | 11.10 |
| Disclosed | 11.13 |
| Type | Bulk anomalous queries (path undisclosed) |
| Damage | 1,811 people; customer addresses, vehicle numbers, employee account data |
| Cause | Bulk anomalous queries from a domestic IP, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.10: Abnormal queries from a specific domestic IP were attempted against the vehicle lease asset management system at a volume that put load on the system; the company blocked them but confirmed a personal data leak. It reported to the FSS on the same day. [Reported]
- 11.13: It announced the leak via a notice on its website and shut down the system and servers. It said the system is unrelated to financial transactions. [Official]
- 11.13: It explained that the leak covers 1,811 people, including 20 customers and 1,791 employees and vendor staff, and that the number may fall due to double counting. [Reported]

## 2. Attack Techniques

- Abnormal queries were attempted in bulk from a specific domestic IP; the company blocked them immediately, but personal data had already been extracted. [Reported] ([MTN, KB Capital leaks personal data in hacking attack… "anomalous queries from domestic IP" (2026.11.13)](https://news.mtn.co.kr/article/2026111310215277321))
- The company said the hacking was not done through takeover of employee accounts; the intrusion method and attacker have not been identified. [Reported] ([Herald Corporation (헤럴드경제), KB Capital hacking leaks personal data of 1,811 customers, employees and vendor staff (2026.11.13)](https://biz.heraldcorp.com/article/10936246))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: MTN; Herald Corporation; web search (KB캐피탈 임대자산관리시스템)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking that the lease asset management system's query APIs/screens have object-level authorization checks and no possibility of authentication bypass.
- **Cause undisclosed:** Set query volume threshold alerts and automatic blocking per IP/account to cut off bulk queries before a leak.

## References

- MTN, KB Capital leaks personal data in hacking attack… "anomalous queries from domestic IP" (2026.11.13): https://news.mtn.co.kr/article/2026111310215277321
- Herald Corporation, KB Capital hacking leaks personal data of 1,811 customers, employees and vendor staff (2026.11.13): https://biz.heraldcorp.com/article/10936246

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
