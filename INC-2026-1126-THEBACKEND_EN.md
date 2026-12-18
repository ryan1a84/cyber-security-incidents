# [Incident Record] TheBackend (game server BaaS)

> Summary: 53 admin accounts. Service vulnerability; even two-factor authentication data was queried.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1126-THEBACKEND |
| Target | TheBackend (뒤끝) (game server BaaS) |
| Category | Domestic Game |
| Occurred | 11.26 |
| Disclosed | 11.26 |
| Type | - |
| Damage | 53 admin accounts |
| Cause | Service vulnerability; even two-factor authentication data was queried |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- November 8: An earlier incident occurred in which admin privileges were hijacked through a flaw in community login integration [Reported].
- November 26 20:55 – 28 00:21: Console account and sub-admin (GM) account data was queried through a service vulnerability, including two-factor authentication settings for some accounts [Official].

### Downstream/chain impact and follow-up notices

- 12.1: AFI (에이에프아이) issued a notice that about 2.9% of console accounts (15 console, 38 sub-admin, some including two-factor authentication settings) were queried by exploitation of a service vulnerability from 20:55 on 11.26 to 0:21 on 11.28, and announced a two-factor authentication reset, expiry of all sessions, and a switch to email-verification login from 12.8. [Reported]

## 2. Attack Techniques

- The attack was recognized at 00:00 on November 28 and the service was blocked. [Official] ([Dailysecu (데일리시큐), TheBackend hacked again… 2.9% of console accounts leaked (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209921))
- Queried items include email, one-way-hashed passwords, company name, team login URL and GM project lists. [Official] ([Dailysecu, TheBackend hacked again… 2.9% of console accounts leaked (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209921))
- 2FA was reset for accounts whose two-factor data was queried, and all console sessions were expired. [Official] ([Dailysecu, TheBackend hacked again… 2.9% of console accounts leaked (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209921))
- Unused password reset and sign-up verification links were invalidated and DB access scope was reduced. [Official] ([Dailysecu, TheBackend hacked again… 2.9% of console accounts leaked (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209921))
- From December 8, console login switches from passwords to email verification. [Official] ([Dailysecu, TheBackend hacked again… 2.9% of console accounts leaked (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209921))
- The vulnerability type was not disclosed, and the root cause was said to be under investigation. [Official] ([Dailysecu, TheBackend hacked again… 2.9% of console accounts leaked (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209921))

## 3. Prevention Checkpoints

- **Account lookups:** Review authorization checks on functions that return console/GM account data.
- **Bulk queries:** Catch bulk queries of console account data with real-time alerts.
- **Two-factor data:** Separate 2FA settings from account lookup responses and general DB privileges.

## References

- Dailysecu, TheBackend console account leak (2026.12.3): https://www.dailysecu.com/news/articleView.html?idxno=209921

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
