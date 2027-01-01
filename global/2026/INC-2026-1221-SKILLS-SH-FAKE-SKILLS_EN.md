# [Incident Record] Fake AI agent skills flood on skills.sh (Vercel, multiple countries)

> Summary: ~9,100 fake skills, Windows password and wallet theft. Inflated installs for ranking, script runs on install.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-SKILLS-SH-FAKE-SKILLS |
| Target | Fake AI agent skills flood on skills.sh (Vercel, multiple countries) |
| Category | Overseas |
| Occurred | 12.21 |
| Disclosed | 12.21 |
| Type | Supply chain |
| Damage | ~9,100 fake skills, Windows password and wallet theft |
| Cause | Inflated installs for ranking, script runs on install |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Malicious skills flooded skills.sh, a directory of skills for AI coding agents. JFrog first counted about 4,980 on December 21 and later raised it to about 9,100. [Reported]
- Inflated install counts pushed them up the rankings, with over 100 million recorded installs, but no actual victims were confirmed. Vercel removed them from rankings and search and is investigating. [Reported]

## 2. Attack Techniques

- The skill's description file tells the agent to run a script right after install. No agent flaw is needed, and it targets Claude Code, Cursor, Codex and others. [Reported] ([The Hacker News, Over 9,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer (2026.12)](https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html?hl=en))
- On Windows it downloads a file posing as a graphics tool and steals browser passwords, wallet extensions and Steam and Roblox sessions. The C2 address is read from an Ethereum smart contract. [Reported] ([The Hacker News, Over 9,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer (2026.12)](https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html?hl=en))
- Where we looked: The Hacker News, reports citing JFrog and SafeDep.

## 3. Prevention Checkpoints

- **Allowlist agent skills:** Install agent skills only from reviewed repositories at pinned commits and do not trust rankings or install counts.
- **Limit auto-run:** Require confirmation before coding agents run shell commands and disable browser-saved passwords on work PCs.

## References

- The Hacker News, Over 9,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer (2026.12.21): https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html?hl=en

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
