# [Incident Record] Multicampus (멀티캠퍼스) (learning platform)

> Summary: About 70,000 people (provisional). External access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1111-MULTICAMPUS |
| Target | Multicampus (learning platform) |
| Category | Domestic |
| Occurred | 11.9 |
| Disclosed | 11.11 |
| Type | Unauthorized access |
| Damage | About 70,000 people (provisional) |
| Cause | External access, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- An education platform that gathered employee data from many companies in one place was breached, and the employee numbers, departments and job titles of about 70,000 client-company employees were leaked along with it [Official]. Such data can be used directly for targeted phishing (spear phishing) [Inferred].

## 2. Attack Techniques

- The breached target was a cloud-based online learning platform operated by Multicampus. [Reported] ([Dailysecu (데일리시큐), Multicampus leaks data of about 70,000 employees (2026.11.12)](https://www.dailysecu.com/news/articleView.html?idxno=209491))
- Account takeover, access control misconfiguration and exploitation of system vulnerabilities have been mentioned as possibilities but are unconfirmed. [Inferred] ([Dailysecu, Multicampus leaks data of about 70,000 employees (2026.11.12)](https://www.dailysecu.com/news/articleView.html?idxno=209491))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking MFA on admin accounts and access control settings of the cloud learning platform.
- **Client HR data:** Reduce the employee number, department and job title fields the education platform collects.

## References

- Dailysecu, Multicampus leaks data of about 70,000 employees (2026.11.12): https://www.dailysecu.com/news/articleView.html?idxno=209491
- Safe Times (세이프타임즈), Multicampus leak and request to delay reporting (2026.11.17): https://www.safetimes.co.kr/news/articleView.html?idxno=247565

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
