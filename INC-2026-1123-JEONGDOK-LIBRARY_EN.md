# [Incident Record] Seoul Metropolitan Office of Education (서울시교육청) Jeongdok Public Library (정독도서관) (website user satisfaction survey)

> Summary: Names and mobile phone numbers of 636 survey participants (936 records including duplicates). Non-public data viewed by arbitrarily manipulating the website's page code.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1123-JEONGDOK-LIBRARY |
| Target | Seoul Metropolitan Office of Education Jeongdok Public Library (website user satisfaction survey) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 11.23 |
| Type | Web vulnerability (unauthorized viewing) |
| Damage | Names and mobile phone numbers of 636 survey participants (936 records including duplicates) |
| Cause | Non-public data viewed by arbitrarily manipulating the website's page code |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.20: On the last day of the survey, the Seoul Metropolitan Office of Education became aware that information on participants in the Jeongdok Library website satisfaction survey had been viewed abnormally, and reported it to the Ministry of Education and the Personal Information Protection Commission (PIPC). [Reported]
- 11.23: The Office of Education notified users by text message that names and mobile phone numbers collected for gift coupon delivery had leaked. 636 people (936 records including duplicates) were affected. [Reported]
- 11.23: It said it had made survey participant information unviewable and was investigating whether it was an external intrusion or an insider. [Reported]

## 2. Attack Techniques

- The Office of Education said information not visible through normal website use was viewed by an abnormal method of arbitrarily manipulating the page code. [Reported] ([Boannews (보안뉴스), Jeongdok Library personal information leak... names and numbers of 636 gift coupon recipients (2026.11.23)](https://www.boannews.com/news/articleView.html?idxno=147470))

## 3. Prevention Checkpoints

- **Survey and event pages:** Do not rely on hiding participant lists and contact details on screen; change it so they are delivered only after a server-side permission check.
- **Detection:** Check the integrated library website logs for abnormal parameters and response sizes to see whether the same kind of viewing happened in other menus.
- **Damage reduction:** Destroy contact details used for sending prizes right after sending, and store them separately from survey responses.

## References

- Boannews, Jeongdok Library personal information leak... names and numbers of 636 gift coupon recipients (2026.11.23): https://www.boannews.com/news/articleView.html?idxno=147470

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
