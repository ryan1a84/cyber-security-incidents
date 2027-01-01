# [Incident Record] itch.io (indie game marketplace, USA)

> Summary: Pre-April 2015 accounts: email, password hashes, purchases; source code. Old data and source code taken from a legacy server, entry path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-ITCH-IO |
| Target | itch.io (indie game marketplace, USA) |
| Category | Overseas Game Company |
| Occurred | 12.15 |
| Disclosed | 12.23 |
| Type | Data leak |
| Damage | Pre-April 2015 accounts: email, password hashes, purchases; source code |
| Cause | Old data and source code taken from a legacy server, entry path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- On December 15 an attacker entered an older server at indie game marketplace itch.io and took an April 2015 database copy and a 2013 copy of the website source code. Later accounts and current infrastructure were not affected. [Official]
- Usernames, email addresses, password hashes and guest purchase history were taken, and some records include IP addresses, names, addresses and seller payout details. [Official]
- Exposed API keys, login links and tokens were cancelled and old passwords were disabled on about 43,000 accounts. [Official]

## 2. Attack Techniques

- Using API keys in the copy that still worked, the attackers read profile and earnings data of some accounts and entered 10 accounts through 2015 email verification links. [Official] ([itch.io, Security incident 2026 (2026.12)](https://itch.io/docs/general/security-incident-2026))
- They claimed 575 old purchases and obtained some external keys, which the company reversed. [Official] ([itch.io, Security incident 2026 (2026.12)](https://itch.io/docs/general/security-incident-2026))
- How the attackers entered the older server is undisclosed. [Official] ([itch.io, Security incident 2026 (2026.12)](https://itch.io/docs/general/security-incident-2026))
- Where we looked: itch.io notice, BleepingComputer.

## 3. Prevention Checkpoints

- **Retire legacy servers:** List servers no longer in use and destroy them with the old database copies and source code they hold.
- **Expire links and tokens:** Give verification links, login links and API keys an expiry date and revoke old ones in bulk.
- **Upgrade old hashes:** Strengthen password hashes stored at low cost factors or force a reset at next login.

## References

- itch.io, Security incident 2026 (2026.12): https://itch.io/docs/general/security-incident-2026
- BleepingComputer, Game marketplace itch.io discloses data breach affecting early users (2026.12.23): https://www.bleepingcomputer.com/news/security/game-marketplace-itchio-discloses-data-breach-affecting-early-users/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
