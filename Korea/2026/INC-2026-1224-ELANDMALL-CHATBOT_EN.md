# [Incident Record] E-Land World (이랜드월드) (E-Land Mall customer chatbot)

> Summary: Signs that some member numbers and IDs were viewed; other items and scale under review. Outside access to the chatbot system; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-ELANDMALL-CHATBOT |
| Target | E-Land World (이랜드월드) (E-Land Mall customer chatbot) |
| Category | Domestic |
| Occurred | 12.24 |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | Signs that some member numbers and IDs were viewed; other items and scale under review |
| Cause | Outside access to the chatbot system; method undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.24, 01:19 to 02:41: Abnormal access to the customer chatbot continued. [Reported]
- 12.24, about 10:05: The company noticed, blocked the chatbot and reported it. The notice came on 12.28. [Reported]

## 2. Attack Techniques

- The chatbot was the way in. The method and flaw type are undisclosed. [Reported] ([Boan News, E-Land Mall support chatbot hacked (2026.12.28)](https://www.boannews.com/news/articleView.html?idxno=148286))
- Where we looked: Boan News, Weekly Hankook.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check that member lookups called by the chatbot return only the user’s own data.
- **Chatbot rights:** Let the chatbot server account read only the fields support needs.

## References

- Boan News, E-Land Mall support chatbot hacked (2026.12.28): https://www.boannews.com/news/articleView.html?idxno=148286
- Weekly Hankook, Unauthorized access to E-Land Mall chatbot (2026.12.28): https://weekly.hankooki.com/news/articleView.html?idxno=7200871

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
