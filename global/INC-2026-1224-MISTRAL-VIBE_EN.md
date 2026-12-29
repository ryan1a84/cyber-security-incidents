# [Incident Record] Mistral AI (AI coding and work tool Vibe, France)

> Summary: Customer source code, uploaded files, session history and any keys in them may be exposed; customer count undisclosed. Unauthorized access to cloud sandboxes, system credentials stolen; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-MISTRAL-VIBE |
| Target | Mistral AI (AI coding and work tool Vibe, France) |
| Category | Overseas |
| Occurred | Early 11 |
| Disclosed | 12.24 |
| Type | Unauthorized access |
| Damage | Customer source code, uploaded files, session history and any keys in them may be exposed; customer count undisclosed |
| Cause | Unauthorized access to cloud sandboxes, system credentials stolen; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- Early November: an intruder reached some of the cloud workspaces (sandboxes) behind Vibe. Only sandboxes created on 11.3 and 11.4 and active during the attack are affected. [Reported]
- The company said it contained the access within hours, revoked the stolen system credentials and shut down the affected sandboxes. [Reported]
- 12.24: customers were notified more than 50 days after the attack, and the company confirmed it to the press on 12.27. It said it cannot confirm exactly what was copied. [Reported]
- Separate from the May TanStack supply chain attack (INC-2026-0511-TANSTACK-SUPPLY-CHAIN). [Reported]

## 2. Attack Techniques

- The intrusion method is undisclosed. The company did not say whether a sandbox flaw or stolen internal credentials were the cause. [Reported] ([TechRadar, Mistral reveals security incident hit AI vibe sandboxes (2026.12.28)](https://www.techradar.com/pro/security/we-cannot-confirm-precisely-what-data-was-present-mistral-reveals-security-incident-hit-ai-vibe-sandboxes))
- Coding sandboxes hold a GitHub token that can clone repositories and push commits. No token misuse has been reported. [Reported] ([The Hacker News, Intruder Breached Mistral AI’s Vibe Sandboxes (2026.12.28)](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html))
- Where we looked: SecurityWeek, The Hacker News, TechRadar, SC World. The company’s security advisory list has no entry for this incident (as of 12.28).

## 3. Prevention Checkpoints

- **Vibe customers:** Reissue GitHub tokens, API keys and cloud keys used in 11.3–11.4 tasks and check their use after 11.4.
- **AI coding tools:** Grant access only to the repositories a task needs and put only short-lived keys in sandboxes.

## References

- SecurityWeek, Mistral AI Discloses Security Breach Affecting Vibe Users (2026.12.28): https://www.securityweek.com/mistral-ai-discloses-security-breach-affecting-vibe-users/
- The Hacker News, Intruder Breached Mistral AI’s Vibe Sandboxes (2026.12.28): https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html
- TechRadar, Mistral reveals security incident hit AI vibe sandboxes (2026.12.28): https://www.techradar.com/pro/security/we-cannot-confirm-precisely-what-data-was-present-mistral-reveals-security-incident-hit-ai-vibe-sandboxes

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
