# [Incident Record] Nexpace (넥스페이스) (MapleStory Universe off-chain server)

> Summary: Some users' wallet addresses, nicknames, access logs and partial emails. Unauthorized access to off-chain server; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-MAPLESTORY-UNIV |
| Target | Nexpace (넥스페이스) (MapleStory Universe off-chain server) |
| Category | Domestic Game |
| Occurred | 11.12 |
| Disclosed | 11.13 |
| Type | Unauthorized server access (path undisclosed) |
| Damage | Some users' wallet addresses, nicknames, access logs and partial emails |
| Cause | Unauthorized access to off-chain server; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.12: The operators confirmed unauthorized external access to part of the off-chain server infrastructure, blocked the access path, and switched the entire service to emergency maintenance from 1:43 p.m. [Reported]
- 11.13: They said access to some users' wallet addresses, nicknames, access logs and parts of email addresses was confirmed, and that real names, phone numbers, KYC and payment card information were not included. [Reported]
- 11.13: They explained that wallet private keys are not stored in the service systems, operational keys were not exposed, and there were no cases of asset movement or theft. [Reported]

## 2. Attack Techniques

- The operators did not disclose the intrusion path or vulnerability. [Reported] ([ZDNet Korea (지디넷코리아), Nexpace blocks unauthorized server access…"no asset loss" (2026.11.13)](https://zdnet.co.kr/view?no=20261113145025))
- They revoked credentials obtained by the unauthorized party, replaced affected servers, and decided to rotate all operational keys before resuming service. [Reported] ([ZDNet Korea, Nexpace blocks unauthorized server access…"no asset loss" (2026.11.13)](https://zdnet.co.kr/view?no=20261113145025))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: ZDNet Korea; web search (MapleStory Universe off-chain server)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review where session keys, API keys and cloud credentials stored or used on off-chain servers are kept and their permission scope, and rotate all exposed keys.
- **Cause undisclosed:** Separate operational keys from service servers, and set up detection rules that catch anomalies in key use and server access in real time.

## References

- ZDNet Korea, Nexpace blocks unauthorized server access…"no asset loss" (2026.11.13): https://zdnet.co.kr/view?no=20261113145025

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
