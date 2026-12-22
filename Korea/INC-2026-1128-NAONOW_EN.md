# [Incident Record] NaoNow (나오나우) (children's video English lesson operations system)

> Summary: Lesson bookings cancelled without authorization; lesson counts and coupon records altered. Unauthorized outsider access to the operations system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1128-NAONOW |
| Target | NaoNow (children's video English lesson operations system) |
| Category | Domestic |
| Occurred | 11.19 |
| Disclosed | 11.28 |
| Type | Unauthorized operations system access, data tampering |
| Damage | Lesson bookings cancelled without authorization; lesson counts and coupon records altered |
| Cause | Unauthorized outsider access to the operations system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.19: The first anomaly appeared, with some lesson bookings being cancelled abnormally. The unauthorized access continued until the 27th. [Reported]
- 11.24: The link between external access and booking cancellations was confirmed, and additional damage was found on the 26th. [Reported]
- 11.28: The company stated on its website that unauthorized outsider access to the operations system caused lesson booking cancellations, changes to remaining lesson counts and corruption of discount coupon records. [Reported]
- 11.29: Whether students' English names, gender and age group and parents' emails and phone numbers were viewed or exfiltrated is under investigation; the company said no leak has been confirmed yet. [Reported]

## 2. Attack Techniques

- The initial intrusion path and the scope of privileges the attacker obtained have not been disclosed. [Reported] ([Dailysecu, [Exclusive] Children's video English service NaoNow hacked… hacker cancels lesson bookings without authorization and changes remaining lesson counts (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209829))
- The company notified its cloud service provider of the incident and requested evidence preservation, and reviewed system privileges and account security settings. [Reported] ([Dailysecu, [Exclusive] Children's video English service NaoNow hacked… hacker cancels lesson bookings without authorization and changes remaining lesson counts (2026.11.29)](https://www.dailysecu.com/news/articleView.html?idxno=209829))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu 11.29 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** Apply two-step verification to operations (admin) system accounts and rotate all cloud console keys and admin accounts.
- **Cause undisclosed:** Record who made booking cancellations and lesson pass/coupon changes, and alert on bulk changes by non-operator actors.

## References

- Dailysecu, [Exclusive] Children's video English service NaoNow hacked… hacker cancels lesson bookings without authorization and changes remaining lesson counts (2026.11.29): https://www.dailysecu.com/news/articleView.html?idxno=209829

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
