# [Incident Record] Pan Pacific International Holdings (Don Quijote e-money majica, Japan)

> Summary: 748,515 inquiry records, incl. 547 card numbers and 169 passport numbers. Suspected exploitation of a flaw in inquiry and campaign servers; details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-PPIH-MAJICA |
| Target | Pan Pacific International Holdings (Don Quijote e-money majica, Japan) |
| Category | Overseas |
| Occurred | 12.16 detected |
| Disclosed | 12.18 |
| Type | Data leak |
| Damage | 748,515 inquiry records, incl. 547 card numbers and 169 passport numbers |
| Cause | Suspected exploitation of a flaw in inquiry and campaign servers; details undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 16 the company detected an intrusion into servers holding majica inquiry and campaign data, stopped them the same day and cut the traffic. It announced the incident on December 18. [Reported]
- The leak covers 748,515 customer inquiry records with names, phone numbers and email addresses, plus 547 card numbers, 582 bank account numbers and 169 passport numbers. Contacts at 645 business partners are also included. [Reported]
- No secondary damage had been confirmed as of 15:00 on December 18. [Reported]

## 2. Attack Techniques

- The company believes the attacker entered through a server vulnerability and then reached several databases. [Reported] ([Business+IT (sbbit.jp), report on the majica inquiry record leak (2026.12)](https://www.sbbit.jp/article/cont1/189463))
- The specific vulnerability and full scope are still under investigation. [Reported] ([Business+IT (sbbit.jp), report on the majica inquiry record leak (2026.12)](https://www.sbbit.jp/article/cont1/189463))
- Where we looked: Business+IT, Security NEXT.

## 3. Prevention Checkpoints

- **Sensitive data in inquiry logs:** Automatically find and mask or delete card, passport and account numbers written into support records.
- **Patch side servers:** Scan and patch inquiry and campaign servers on the same schedule as the main service. (based on inferred path)
- **Separate database access:** Split accounts and network zones per server so one breach does not reach other databases.

## References

- Business+IT (sbbit.jp), report on the majica inquiry record leak (2026.12.19): https://www.sbbit.jp/article/cont1/189463
- Security NEXT, 電子マネー「majica」関連サーバに不正アクセス - ドンキ親会社 (2026.12.24): https://www.security-next.com/194602

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
