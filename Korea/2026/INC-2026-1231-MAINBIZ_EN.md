# [Incident Record] Korea MainBiz Association (한국경영혁신중소기업협회) (MainBiz Connect platform)

> Summary: 12 kinds of member data; resident and account numbers in some attachments; scale undisclosed. Attack on a platform hosted on an external cloud; flaw type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-MAINBIZ |
| Target | Korea MainBiz Association (한국경영혁신중소기업협회) (MainBiz Connect platform) |
| Category | Domestic |
| Occurred | 12.19–12.21 |
| Disclosed | 12.31 |
| Type | Unauthorized access |
| Damage | 12 kinds of member data; resident and account numbers in some attachments; scale undisclosed |
| Cause | Attack on a platform hosted on an external cloud; flaw type undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.19–12.21: The platform was attacked and member data and attachments leaked. [Reported]
- 12.21: The service was paused, the flaw fixed, and the platform reopened. [Reported]
- 12.31: A notice was posted. No password leak is confirmed. [Reported]

## 2. Attack Techniques

- The association fixed a flaw but did not name it. It reset accounts still using initial passwords. [Reported] ([Naeoe Economic TV, MainBiz platform breached (2027.1.2)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030088))
- Where we looked: Naeoe Economic TV, a tracking site. The notice was not read directly.

## 3. Prevention Checkpoints

- **Attachments:** Make sure no attachment opens by URL alone and check rights on every download. (based on inferred path)
- **Application papers:** Delete resident numbers and bank copies once the review ends.

## References

- Naeoe Economic TV, MainBiz platform breached (2027.1.2): https://www.nbntv.co.kr/news/articleView.html?idxno=4030088

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
