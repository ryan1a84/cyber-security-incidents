# [Incident Record] University of Seoul (서울시립대학교) (website)

> Summary: Portal IDs, student numbers, tokens and session values of 15 members. An external attacker abnormally accessed the website and looked up data (method undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1116-UOS-HOMEPAGE |
| Target | University of Seoul (website) |
| Category | Domestic |
| Occurred | 10.18 |
| Disclosed | 11.16 |
| Type | Web compromise / unauthorized lookup |
| Damage | Portal IDs, student numbers, tokens and session values of 15 members |
| Cause | An external attacker abnormally accessed the website and looked up data (method undisclosed) |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.18: Around 5:44 p.m., an external attacker abnormally accessed the website and looked up member data at random. [Reported]
- 11.3: The university became aware of the incident. [Reported]
- 11.11: It asked the Seoul Dongdaemun Police Station to investigate and reported to the Ministry of Education. [Reported]
- 11.16: It posted a "Notice of personal data leak related to website security incident," disclosing exposure of 15 members' portal IDs, staff/student numbers, status codes, domains, login status and time, token values and session values. It said resident registration numbers and the like were not leaked. [Official/Reported]

## 2. Attack Techniques

- The university said only that an external attacker abnormally accessed the website, without disclosing the vulnerability or method. Whether the exposed tokens and session values were used for account takeover was not confirmed. [Reported] ([Dailysecu (데일리시큐), University of Seoul website hack leaks personal data... police asked to investigate (2026.11.16)](https://www.dailysecu.com/news/articleView.html?idxno=209554))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; web search (University of Seoul website security incident)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Revoke exposed tokens and sessions immediately, and check whether website functions that return login status or session values can be called without authentication.
- **Detection delay:** Since it took over two weeks from compromise to awareness, set up alerts on abnormal patterns in member-info lookup logs.

## References

- Dailysecu, University of Seoul website hack leaks personal data... police asked to investigate (2026.11.16): https://www.dailysecu.com/news/articleView.html?idxno=209554

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
