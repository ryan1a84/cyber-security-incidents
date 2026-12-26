# [Incident Record] Cashless Promotion Council (Mynapoint phase 2 secretariat, Japan)

> Summary: 57,795 inquiry records confirmed; 67,159 submitted documents possibly leaked. Created a user account, then gained admin rights through a permission flaw.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-CASHLESS-MYNAPOINT2 |
| Target | Cashless Promotion Council (Mynapoint phase 2 secretariat, Japan) |
| Category | Overseas |
| Occurred | 12.8 detected |
| Disclosed | 12.18 |
| Type | Data leak |
| Damage | 57,795 inquiry records confirmed; 67,159 submitted documents possibly leaked |
| Cause | Created a user account, then gained admin rights through a permission flaw |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- An intrusion into the secretariat system of the government's Mynapoint phase 2 points program was detected on December 8 and the system was stopped. The internal affairs ministry announced the leak on December 18. [Reported]
- 57,795 inquiry records, 5,929 payment service change applications, and municipal and payment operator contacts leaked. 163,808 files with personal data and 67,159 submitted documents may also have leaked. [Reported]
- My Number identifiers and card PINs are not held and are not affected. [Reported]

## 2. Attack Techniques

- A third party created a user account and used a permission-setting flaw to gain administrator rights. [Reported] ([Business+IT (sbbit.jp), data leak at Mynapoint phase 2 secretariat (2026.12)](https://www.sbbit.jp/article/cont1/189442))
- The root cause is still under investigation. [Reported] ([Business+IT (sbbit.jp), data leak at Mynapoint phase 2 secretariat (2026.12)](https://www.sbbit.jp/article/cont1/189442))
- Where we looked: Business+IT, ScanNetSecurity (headline).

## 3. Prevention Checkpoints

- **Test for privilege escalation:** Before every release, test calling admin functions with an ordinary account.
- **Clean up finished programs:** Set a retention deadline and archive or delete secretariat systems and documents once a program ends.
- **Restrict sign-up:** Make operator portals invitation-only so outsiders cannot create accounts.

## References

- Business+IT (sbbit.jp), data leak at Mynapoint phase 2 secretariat (2026.12.18): https://www.sbbit.jp/article/cont1/189442
- ScanNetSecurity, Mynapoint phase 2 secretariat breach (2026.12.25): https://scan.netsecurity.ne.jp/article/2026/12/25/57166.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
