# [Incident Record] Webzen (웹젠) (MU Monarch operations server, external contractor)

> Summary: Account numbers, characters, access logs and purchase history may have leaked; scale undisclosed. Suspected unauthorized access to the MU Monarch operations server managed by an external contractor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-WEBZEN-MU-MONARCH |
| Target | Webzen (웹젠) (MU Monarch operations server, external contractor) |
| Category | Domestic Game |
| Occurred | 12.17 (signs found) |
| Disclosed | 12.18 |
| Type | Suspected breach of contractor-managed server |
| Damage | Account numbers, characters, access logs, purchase history may have leaked; scale undisclosed |
| Cause | Suspected unauthorized access to an operations server managed by an external contractor; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-20 |

## 1. Incident Overview

- 12.17: The company found signs of suspected unlawful external access. [Reported]
- 12.18 around 14:00: It became aware of a suspected personal data leak, and at 20:16 posted a notice on its website about the possible leak. It reported to KISA the same day. [Reported]
- Items that may have leaked are internal account numbers, server, character name, level, combat power, access logs, point changes and purchase history. Payment methods, phone numbers and emails were not included, the company said. Whether data actually leaked and the scale are under investigation. [Reported]
- It said it would give items, targets, timing and details if a leak is confirmed, and would also announce it if no leak is found. [Reported]

## 2. Attack Techniques

- The breached system was a server managed by an external contractor to run MU Monarch. The contractor name, intrusion time and path were not disclosed. [Reported] ([Dailysecu, Webzen 'MU Monarch' operations server suspected hacked… customer personal data may have leaked (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210367))
- Webzen blocked external access to the server, stopped its operation, and is checking and fixing weaknesses in access restriction and data lookup functions. Whether a lookup function was used in the intrusion was not stated. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210367))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
- Where we looked: Dailysecu report, game media search (no further disclosure).

## 3. Prevention Checkpoints

- **Outsourced operations servers:** Put access IP restriction, multi-factor authentication and access log retention into contracts for contractor-managed servers, and check them.
- **Data lookup functions:** Add permission checks and volume limits to lookup functions in operations tools, and alert on bulk lookups.
- **Game accounts:** If account numbers and access logs leaked, watch for abnormal logins and in-game currency movement, and keep warning users about Webzen impersonation phishing.

## References

- Dailysecu, Webzen 'MU Monarch' operations server suspected hacked… customer personal data may have leaked (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210367

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
