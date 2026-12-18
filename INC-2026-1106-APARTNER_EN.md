# [Incident Record] Dukkubi Sesang (두꺼비세상) (Apartment living platform Apartner (아파트너))

> Summary: Some users' mobile phone numbers, number of people undisclosed. Unauthorized external access to the data export function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1106-APARTNER |
| Target | Dukkubi Sesang (Apartment living platform Apartner) |
| Category | Domestic |
| Occurred | 10.23 |
| Disclosed | 11.6 |
| Type | Unauthorized access |
| Damage | Some users' mobile phone numbers, number of people undisclosed |
| Cause | Unauthorized external access to the data export function |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.23: Twice, at 10:36 and 14:41, an external third party accessed the data export function and exfiltrated a file containing mobile phone numbers. [Official]
- 11.4: Around 14:00 the operator became aware of the incident. [Official]
- 11.6: Users were notified by text message, with the explanation that names, building/unit numbers, resident registration numbers, passwords and payment information were not in the file. [Official]

## 2. Attack Techniques

- An external third party gained unauthorized access to the data export function and exfiltrated a file. [Official] ([Money Today (머니투데이) (published on Supple (서플)), Data leak at 'Apartner', used by residents of about 4,000 complexes… mobile phone numbers exfiltrated (2026.11.6)](https://supple.kr/news/cmw4qhrlbp52mal9pra6o93bj))
- It took about 12 days from exfiltration to detection. [Reported] ([Money Today (published on Supple), Data leak at 'Apartner', used by residents of about 4,000 complexes… mobile phone numbers exfiltrated (2026.11.6)](https://supple.kr/news/cmw4qhrlbp52mal9pra6o93bj))

## 3. Prevention Checkpoints

- **Data export function:** Verify the user's permissions and the target scope on the server for every call. (based on inferred path)
- **Catching it earlier:** Log export runs and set alerts on bulk or abnormal exports to cut the 12-day detection time.

## References

- Money Today (published on Supple), Data leak at 'Apartner', used by residents of about 4,000 complexes… mobile phone numbers exfiltrated (2026.11.6): https://supple.kr/news/cmw4qhrlbp52mal9pra6o93bj

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
