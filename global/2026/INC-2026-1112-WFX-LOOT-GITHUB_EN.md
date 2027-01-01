# [Incident Record] wfx-loot credential theft across GitHub repositories (many countries)

> Summary: Malicious commits in 8,093 public repos; signs of execution in over 1,800. Stolen developer and bot tokens used to plant malware in GitHub Actions.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-WFX-LOOT-GITHUB |
| Target | wfx-loot credential theft across GitHub repositories (many countries) |
| Category | Overseas |
| Occurred | 11.10 |
| Disclosed | 11.12 |
| Type | Supply chain |
| Damage | Malicious commits in 8,093 public repos; signs of execution in over 1,800 |
| Cause | Stolen developer and bot tokens used to plant malware in GitHub Actions |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 11.10: About 4,800 compromised accounts sent probe pull requests to 61,764 repositories to test access. [Reported]
- Where access worked, malware went into workflows, CI scripts and npm install hooks. Changes were then reverted. [Reported]

## 2. Attack Techniques

- Valid tokens were used, not a GitHub Actions flaw. How they were obtained is undisclosed. [Reported] ([SecurityWeek, Attacker Targets 60,000 GitHub Repositories (2026.11.12)](https://www.securityweek.com/attacker-targets-60000-github-repositories-in-credential-theft-campaign/))
- The malware looks for GitHub tokens, repository secrets, and cloud and AI service keys. [Reported] ([SecurityWeek, Attacker Targets 60,000 GitHub Repositories (2026.11.12)](https://www.securityweek.com/attacker-targets-60000-github-repositories-in-credential-theft-campaign/))
- Where we looked: SecurityWeek (citing Aikido, StepSecurity and SafeDep).

## 3. Prevention Checkpoints

- **Tokens:** Cut the scope and lifetime of personal and bot tokens and remove unused ones.
- **Workflows:** Look for workflow files changed and then reverted since November.

## References

- SecurityWeek, Attacker Targets 60,000 GitHub Repositories (2026.11.12): https://www.securityweek.com/attacker-targets-60000-github-repositories-in-credential-theft-campaign/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
