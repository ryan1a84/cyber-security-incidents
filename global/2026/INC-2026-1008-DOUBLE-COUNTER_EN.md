# [Incident Record] Double Counter (Discord verification bot, France)

> Summary: Discord alt-account blocking bot Double Counter breached; information on about 28 million accounts leaked. An abandoned server and an exposed analytics tool were the foothold.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1008-DOUBLE-COUNTER |
| Target | Double Counter (Discord verification bot, France) |
| Category | Overseas |
| Occurred | 10.4 |
| Disclosed | 10.8 |
| Type | Data leak |
| Damage | IDs and IPs of about 28 million Discord accounts; 1 million emails |
| Cause | Vulnerabilities in an abandoned old server and an exposed analytics tool → admin credentials stolen |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Double Counter, a verification and alt-account blocking service for Discord communities, confirmed an intrusion lasting about 6 hours on October 4 [Official].
- About 28 million Discord user IDs and names, about 27 million IPs and approximate locations, and about 1 million emails were leaked [Reported].
- Using the stolen bot token, the attacker sent spam invites to about 50 large communities, and USD 7,316 was fraudulently charged to the company card [Official].

## 2. Attack Techniques

- The attacker first broke into an abandoned server left in the former OVH hosting environment. [Official] ([Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8)](https://cybernews.com/security/discord-user-data-breach/))
- Through a vulnerability in an externally exposed analytics tool, it obtained admin credentials and entered the cloud infrastructure. [Official] ([Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8)](https://cybernews.com/security/discord-user-data-breach/))
- It opened a shell in the running bot container, extracted the Discord bot token, and impersonated the bot. [Official] ([Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8)](https://cybernews.com/security/discord-user-data-breach/))
- The company said the cold storage DB covering about 58 million people and the behavioral data DB were not accessed. [Official] ([Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8)](https://cybernews.com/security/discord-user-data-breach/))

## 3. Prevention Checkpoints

- **Abandoned assets:** Decommission servers and DBs in former hosting environments when the service ends, and regularly look for servers not in the asset inventory.
- **Analytics tools:** Block public exposure of production analytics and monitoring tools and enforce MFA on admin accounts.
- **Bot tokens:** Move tokens kept in container environment variables to a secrets management tool, and revoke and reissue immediately upon abnormal sending.

## References

- Cybernews, Hackers take over Discord security bot, spam groups, and steal from credit cards (2026.10.8): https://cybernews.com/security/discord-user-data-breach/
- GRC Solutions, Global data breaches and cyber attacks in October 2026 (2026.11): https://grcsolutions.io/global-data-breaches-and-cyber-attacks-in-october-2026-at-least-67-6-million-breached-records/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
