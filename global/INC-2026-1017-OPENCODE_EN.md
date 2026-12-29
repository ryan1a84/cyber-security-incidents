# [Incident Record] OpenCode (AI coding tool, web console, US)

> Summary: AI provider API keys of 1.4% of Console users exposed; users reported charges of hundreds to 1,700 dollars. Unauthorized access to a legacy system due for retirement; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1017-OPENCODE |
| Target | OpenCode (AI coding tool, web console, US) |
| Category | Overseas |
| Occurred | 10.17 |
| Disclosed | 10.17 |
| Type | Data leak |
| Damage | AI provider API keys of 1.4% of Console users exposed; users reported charges of hundreds to 1,700 dollars |
| Cause | Unauthorized access to a legacy system due for retirement; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 10.17: API keys for providers such as OpenAI, Anthropic and Google that users saved in the Console were exposed, from 00:30 UTC at the earliest. [Reported]
- The company announced it the same day and emailed those affected. It said the app and command-line tool were not affected. [Reported]
- AI providers blocked the exposed keys, and OpenCode said refunds for the misuse were underway. [Reported]

## 2. Attack Techniques

- A legacy system being decommissioned was breached. How the attacker got in and whether the keys were encrypted are undisclosed. [Reported] ([Vibe Incidents, OpenCode breach may have exposed Console provider keys (2026.10)](https://vibeincidents.com/incidents/opencode-provider-key-exposure-2026-10/))
- The company linked it to a large-scale distillation attack, which mass-collects AI model output. It gave no evidence. [Reported] ([TechCrunch, Hackers hit AI coding tool OpenCode, running up charges on users’ AI accounts (2026.10.19)](https://techcrunch.com/2026/10/19/hackers-hit-ai-coding-tool-opencode-running-up-charges-on-users-ai-accounts/))
- Where we looked: TechCrunch, BleepingComputer, Vibe Incidents. The company’s X post was not read directly.

## 3. Prevention Checkpoints

- **Customers:** Revoke AI provider keys saved in the Console at each provider and check the charges.
- **Systems due for retirement:** Delete stored customer keys first, even before the system is shut down.

## References

- TechCrunch, Hackers hit AI coding tool OpenCode, running up charges on users’ AI accounts (2026.10.19): https://techcrunch.com/2026/10/19/hackers-hit-ai-coding-tool-opencode-running-up-charges-on-users-ai-accounts/
- BleepingComputer, OpenCode hack exposes API keys (2026.10.19): https://bleepingcomputer.com/news/security/opencode-hack-exposes-api-keys-amid-ai-distillation-attacks
- Vibe Incidents, OpenCode breach may have exposed Console provider keys (2026.10): https://vibeincidents.com/incidents/opencode-provider-key-exposure-2026-10/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
