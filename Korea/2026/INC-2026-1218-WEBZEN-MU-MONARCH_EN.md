# [Incident Record] Webzen (웹젠) (MU Monarch operations server, external contractor)

> Summary: Account numbers, characters, access logs and purchase history leaked, some IPs; scale undisclosed. Source IP check bypassed through a flaw to reach the operations server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-WEBZEN-MU-MONARCH |
| Target | Webzen (웹젠) (MU Monarch operations server, external contractor) |
| Category | Domestic Game |
| Occurred | 12.17 (signs found) |
| Disclosed | 12.18 |
| Type | IP check bypass |
| Damage | Account numbers, characters, access logs and purchase history leaked, some IPs; scale undisclosed |
| Cause | Source IP check bypassed through a flaw to reach the operations server |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.17: The company found signs of suspected unlawful external access. [Reported]
- 12.18 around 14:00: It became aware of a suspected personal data leak, and at 20:16 posted a notice on its website about the possible leak. It reported to KISA the same day. [Reported]
- Items that may have leaked are internal account numbers, server, character name, level, combat power, access logs, point changes and purchase history. Payment methods, phone numbers and emails were not included, the company said. Whether data actually leaked and the scale are under investigation. [Reported]
- It said it would give items, targets, timing and details if a leak is confirmed, and would also announce it if no leak is found. [Reported]
- 12.21: A second notice confirmed the leak and widened it from some customers to MU Monarch users. Some customers' IP addresses also leaked. Servers holding names, emails and payment methods are separate, it said. [Reported]
- 12.25: Webzen also confirmed a leak in global MU Online (INC-2026-1223-WEBZEN-MU-ONLINE-GLOBAL). Whether the two share one attack is unconfirmed. [Reported]

## 2. Attack Techniques

- The breached system was a server managed by an external contractor to run MU Monarch. The contractor name, intrusion time and path were not disclosed. [Reported] ([Dailysecu, Webzen 'MU Monarch' operations server suspected hacked… customer personal data may have leaked (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210367))
- Webzen blocked external access to the server, stopped its operation, and is checking and fixing weaknesses in access restriction and data lookup functions. Whether a lookup function was used in the intrusion was not stated. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210367))
- Second notice of 12.21: the attacker used a flaw to bypass the source IP check, entered the operations server, and read and downloaded personal data. [Reported] ([NBN TV, MU Monarch leak confirmed after three days (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029644))
- It was first noticed about 20:27 on 12.17 from an alert on abnormal data extraction. The contractor wording in the first notice was dropped. [Reported] ([NBN TV, MU Monarch leak confirmed after three days (2026.12.24)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029644))
- The type of flaw is undisclosed.
- Where we looked: Dailysecu and NBN TV reports, game media search (no further disclosure).

## 3. Prevention Checkpoints

- **Source IP checks:** Do not trust client-controlled headers such as X-Forwarded-For. Combine network-level blocking with login. (based on inferred path)
- **Outsourced operations servers:** Put access IP restriction, multi-factor authentication and access log retention into contracts for contractor-managed servers, and check them.
- **Data lookup functions:** Add permission checks and volume limits to lookup functions in operations tools, and alert on bulk lookups.
- **Game accounts:** If account numbers and access logs leaked, watch for abnormal logins and in-game currency movement, and keep warning users about Webzen impersonation phishing.

## References

- Dailysecu, Webzen 'MU Monarch' operations server suspected hacked… customer personal data may have leaked (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210367
- NBN TV, MU Monarch leak confirmed after three days (2026.12.24): https://www.nbntv.co.kr/news/articleView.html?idxno=4029644
- Daily Secu, Webzen global MU Online also hacked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210538

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
