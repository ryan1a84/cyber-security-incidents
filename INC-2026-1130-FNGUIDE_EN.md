# [Incident Record] FnGuide (에프앤가이드) (WiseReport, QuantiWise and other web services)

> Summary: Personal data of some members; items and scale under investigation. Abnormal external access exploiting a web service vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1130-FNGUIDE |
| Target | FnGuide (WiseReport, QuantiWise and other web services) |
| Category | Domestic |
| Occurred | 11.29 |
| Disclosed | 11.30 |
| Type | Web vulnerability |
| Damage | Personal data of some members; items and scale under investigation |
| Cause | Abnormal external access exploiting a web service vulnerability |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.29: Abnormal external access was confirmed on some web services including WiseReport, Retamin, QuantiWise and FnSpace. [Reported]
- 11.30: The company announced in a notice that some members' personal data was leaked and said it had completed security patches for the confirmed vulnerability. The leaked items, affected people and scale are under investigation. [Reported]
- 11.30: It urged customers to change passwords and beware of impersonation emails and text messages. [Reported]

## 2. Attack Techniques

- The company said it had completed security patches for the confirmed vulnerability. The vulnerability type was not disclosed. [Reported] ([MTN, FnGuide also leaks personal data… "scale of damage under investigation" (2026.11.30)](https://news.mtn.co.kr/article/2026113017330081252))

## 3. Prevention Checkpoints

- **Web services:** Run regular vulnerability assessments on all research and data web services that handle member information, and patch immediately on discovery. (based on inferred path)
- **Detection:** Detect abnormal requests and bulk member information responses at the web layer in real time with a WAF and log analysis.
- **Reducing damage:** Force password changes for affected members to prevent damage from password reuse.

## References

- MTN, FnGuide also leaks personal data… "scale of damage under investigation" (2026.11.30): https://news.mtn.co.kr/article/2026113017330081252

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
