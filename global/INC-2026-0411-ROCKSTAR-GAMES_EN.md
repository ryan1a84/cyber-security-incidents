# [Incident Record] Rockstar Games (USA)

> Summary: Internal analytics data leaked and extortion. Snowflake accessed via a stolen token from an analytics SaaS (Anodot).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0411-ROCKSTAR-GAMES |
| Target | Rockstar Games (USA) |
| Category | Overseas Game Company |
| Occurred | - |
| Disclosed | 4.11 |
| Type | Data leak |
| Damage | Internal analytics data leaked, public extortion |
| Cause | Snowflake accessed via a stolen token from an analytics SaaS (Anodot) |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- An external analytics tool (Anodot) was breached first, and the tokens stored there were used to raid Rockstar's Snowflake data warehouse [Reported]. The company said only some 'non-material company information' was accessed and players were not affected [Official]. Several companies including Vimeo were hit through the same path (INC-2026-0407-ANODOT-SAAS).

## 2. Attack Techniques

- ShinyHunters breached the cloud analytics and anomaly detection tool Anodot and stole the authentication tokens stored there. [Reported] ([Tom's Hardware, Rockstar Games confirms it was hacked by malicious group — 'ShinyHunters' takes credit (2026.4.11)](https://www.tomshardware.com/tech-industry/cyber-security/rockstar-games-confirms-it-was-hacked-by-malicious-group-shinyhunters-takes-credit-gives-until-april-14-to-pay-ransom-or-risk-leaking-confidential-data-shinyhunters))
- Using these tokens, they logged in to Rockstar's Snowflake account like a legitimate internal user; Snowflake's own security was not breached. [Reported] ([Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13)](https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again))
- Rockstar said 'a limited amount of non-material company information' was accessed and there was no impact on the company or players. [Official] ([Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13)](https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again))
- The group threatened to publish the data unless paid by April 14, and later claimed to have stolen more than 78.6 million records. [Claimed] ([BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28)](https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/))

## 3. Prevention Checkpoints

- **Analytics SaaS integration:** Reduce data warehouse tokens given to external analytics tools to read-only and minimum scope, and rotate them periodically.
- **Data warehouse:** Detect bulk queries and logins from new IPs on integration accounts, and revoke tokens immediately when a vendor breach notice comes out.

## References

- Tom's Hardware, Rockstar Games confirms it was hacked by malicious group — 'ShinyHunters' takes credit (2026.4.11): https://www.tomshardware.com/tech-industry/cyber-security/rockstar-games-confirms-it-was-hacked-by-malicious-group-shinyhunters-takes-credit-gives-until-april-14-to-pay-ransom-or-risk-leaking-confidential-data-shinyhunters
- Computer Weekly, 'Grand Theft Auto' publisher Rockstar hit by hackers again (2026.4.13): https://www.computerweekly.com/news/366641486/Grand-Theft-Auto-publisher-Rockstar-hit-by-hackers-again
- BleepingComputer, Video service Vimeo confirms Anodot breach exposed user data (2026.4.28): https://www.bleepingcomputer.com/news/security/video-service-vimeo-confirms-anodot-breach-exposed-user-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
