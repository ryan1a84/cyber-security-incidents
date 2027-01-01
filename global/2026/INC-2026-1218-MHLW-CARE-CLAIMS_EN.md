# [Incident Record] Ministry of Health, Labour and Welfare (care service disclosure and e-claims systems, Japan)

> Summary: 384 e-claims IDs accessed, payout account changes attempted, 8 systems stopped. Malicious code planted via a flaw in the disclosure system, then used to reach e-claims.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-MHLW-CARE-CLAIMS |
| Target | Ministry of Health, Labour and Welfare (care service disclosure and e-claims systems, Japan) |
| Category | Overseas |
| Occurred | Systems stopped 12.12 |
| Disclosed | 12.18 |
| Type | Unauthorized access |
| Damage | 384 e-claims IDs accessed, payout account changes attempted, 8 systems stopped |
| Cause | Malicious code planted via a flaw in the disclosure system, then used to reach e-claims |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 18 the health ministry announced unauthorized access through 384 IDs to the e-claims system care providers use to bill insurance. Suspicious attempts involved 469 IDs. [Reported]
- Requests to change payout bank accounts and email addresses were found, checked with the providers and voided. No financial damage has been confirmed. [Reported]
- Eight related systems have been down since December 12. The disclosure system's servers are being rebuilt and its return will take considerable time. [Reported]

## 2. Attack Techniques

- Attackers planted malicious code through a vulnerability in the Care Service Information Publication System and used it to reach the e-claims system. [Reported] ([Business+IT (sbbit.jp), unauthorized access to health ministry care systems (2026.12)](https://www.sbbit.jp/article/cont1/189450))
- How the IDs were obtained is still under investigation. [Reported] ([Business+IT (sbbit.jp), unauthorized access to health ministry care systems (2026.12)](https://www.sbbit.jp/article/cont1/189450))
- Where we looked: Business+IT.

## 3. Prevention Checkpoints

- **Split public and billing systems:** Keep separate networks and authentication for public information systems and billing systems.
- **Verify account changes:** Apply payout account changes only after confirming through a registered phone number.
- **Patch public servers:** Set and keep a deadline in days for patching public government servers.

## References

- Business+IT (sbbit.jp), unauthorized access to health ministry care systems (2026.12.19): https://www.sbbit.jp/article/cont1/189450
- MHLW notice (2026.12.18): https://www.mhlw.go.jp/stf/newpage_78152.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
