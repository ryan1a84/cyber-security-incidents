# [Incident Record] Yonsei University (연세대학교) (Yonsei Portal Service)

> Summary: About 10,000 members (reported); student IDs, contact details, login keys, etc. An outsider accessed the portal and queried data by abnormal means.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1022-YONSEI-UNIV |
| Target | Yonsei University (Yonsei Portal Service) |
| Category | Domestic |
| Occurred | 10.20 |
| Disclosed | 10.22 |
| Type | Unauthorized portal query |
| Damage | About 10,000 members (reported); student IDs, contact details, login keys, etc. |
| Cause | An outsider accessed the portal and queried data by abnormal means |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-26 |

## 1. Incident Overview

- 10.20: On two occasions, October 20 19:41–19:43 and October 21 10:04–10:11, an unauthorized outsider accessed the Yonsei Portal Service and queried some members' personal data. [Official]
- 10.22: The university announced the leak, reported to the PIPC, KISA and the Ministry of Education, and requested an investigation. It said student/employee numbers, IDs, mobile phones, emails, and system management items such as last login IP and login key were included, but no resident registration numbers etc. [Official]
- 10.22: The scale was reported as about 10,000 current students, graduates, etc. The roughly 15,000 people in the lead list could not be confirmed in the original source. [Reported]
- 12.24: A second incident hit the main website and academic system. It is recorded separately in INC-2026-1224-YONSEI-UNIV-2. [Reported]

## 2. Attack Techniques

- An unauthorized outsider accessed the Yonsei Portal Service and queried some members' personal data by abnormal means. [Official] ([Yonsei University, Notice of personal data leak and apology (2026.10.22)](https://www.yonsei.ac.kr/bbs/sc/58/944433/artclView.do))
- The university blocked the attacker's IP and the leak path. [Official] ([Yonsei University, Notice of personal data leak and apology (2026.10.22)](https://www.yonsei.ac.kr/bbs/sc/58/944433/artclView.do))

## 3. Prevention Checkpoints

- **Portal query API:** Review server-side authorization checks so that only the logged-in user's own data is returned, and remove internal management items such as login keys from responses. (based on inferred path)
- **Detection:** Catch request patterns that query many members' data in a short time with WAF/log rules.
- **Damage reduction:** Invalidate exposed login keys and sessions and continue warning members about impersonation text messages.

## References

- Yonsei University, Notice of personal data leak and apology (2026.10.22): https://www.yonsei.ac.kr/bbs/sc/58/944433/artclView.do
- SBS Biz, Yonsei University hacked, personal data of about 10,000 students and graduates leaked (2026.10.22): https://biz.sbs.co.kr/amp/article/20000341469

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
