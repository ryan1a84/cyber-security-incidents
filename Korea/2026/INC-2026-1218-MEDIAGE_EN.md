# [Incident Record] MediAge (메디에이지) (health checkup booking and questionnaire)

> Summary: One case confirmed: name, contact, checkup booking, medical history and medication; more under investigation. Booking and questionnaire data viewed with credentials obtained by abusing a server setting.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-MEDIAGE |
| Target | MediAge (메디에이지) (health checkup booking and questionnaire) |
| Category | Domestic |
| Occurred | 12.09–12.15 |
| Disclosed | 12.18 |
| Type | Abuse of server setting |
| Damage | One case confirmed: name, contact, checkup booking, medical history and medication; more under investigation |
| Cause | Booking and questionnaire data viewed with credentials obtained by abusing a server setting |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.9–12.15: Booking and questionnaire lookup functions were accessed without permission. [Reported]
- 12.16: It was noticed about 10:29 a.m. and the server setting was fixed. The notice came on 12.18. [Reported]

## 2. Attack Techniques

- The intruder used credentials obtained from the system. A server setting was abused; which one is undisclosed. [Reported] ([GlobalE (글로벌E) report (2026.12.20)](https://www.globale.co.kr/news/articleView.html?idxno=42368))
- Where we looked: GlobalE (글로벌E) report.

## 3. Prevention Checkpoints

- **Server settings:** Check whether debug pages, config files or environment variables are visible from outside. (based on inferred path)
- **Questionnaire data:** Encrypt medical history separately and verify identity on every lookup.

## References

- GlobalE (글로벌E) report (2026.12.20): https://www.globale.co.kr/news/articleView.html?idxno=42368

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
