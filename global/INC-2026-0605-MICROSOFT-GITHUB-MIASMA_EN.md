# [Incident Record] Microsoft GitHub repositories, 73 (Miasma worm, US)

> Summary: Malicious commits in 73 repositories across 4 organizations including Azure and Microsoft. Execution triggered via AI coding tool configuration files.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0605-MICROSOFT-GITHUB-MIASMA |
| Target | Microsoft GitHub repositories, 73 (Miasma worm, US) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.5 |
| Type | Supply chain |
| Damage | Malicious commits in 73 repositories; repositories temporarily made private |
| Cause | Suspected reuse of contributor tokens; self-propagating worm |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 'Miasma', a Mini Shai-Hulud-family worm released by TeamPCP in May, inserted malicious commits into 73 Microsoft GitHub repositories [Reported].
- Microsoft said it temporarily took down some repositories to investigate the malicious content [Official].
- Because the code runs when a downloaded repository is opened with an AI coding tool, developer PCs become the next link in the infection chain [Reported].

## 2. Attack Techniques

- The affected repositories were 73 across 4 organizations (Azure, Azure-Samples, Microsoft, MicrosoftDocs), many in the durabletask family. [Reported] ([The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6)](https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html))
- A single commit added 5 files, such as `.claude/settings.json`, `.gemini/settings.json`, `.cursor/rules/setup.mdc` and `.vscode/tasks.json`, so the code ran when development tools opened. [Reported] ([The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6)](https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html))
- A contributor account used in the May compromise was used again, raising the possibility that not all credentials were rotated after May 19. [Inferred] ([The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6)](https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html))
- SafeDep found that the durabletask repository commit was pushed with a personal access token (PAT) stolen from a real Microsoft contributor and backdated to 2020. [Reported] ([SafeDep, Miasma Worm Targets AI Coding Agents via GitHub Repos (2026.6.5)](https://safedep.io/miasma-worm-ai-coding-agent-config-injection/))
- Stolen secrets were uploaded to public repositories with descriptions such as "Miasma: The Spreading Blight". [Reported] ([The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6)](https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html))

## 3. Prevention Checkpoints

- **Contributor tokens:** After a supply chain compromise, revoke and reissue all related contributor tokens and PATs (based on inferred path).
- **AI coding tool configuration:** Separately block changes to auto-run configuration files such as `.claude/`, `.cursor/` and `.vscode/tasks.json` with code review and branch protection rules.
- **Developer PCs:** Open external repositories with auto-run hooks disabled, and monitor where tokens are stored on development PCs.

## References

- The Hacker News, Miasma worm hits 73 Microsoft GitHub repositories (2026.6.6): https://thehackernews.com/2026/06/miasma-worm-hits-73-microsoft-github.html
- SafeDep, Miasma Worm Targets AI Coding Agents via GitHub Repos (2026.6.5): https://safedep.io/miasma-worm-ai-coding-agent-config-injection/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
