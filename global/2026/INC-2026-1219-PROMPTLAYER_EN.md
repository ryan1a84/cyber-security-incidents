# [Incident Record] PromptLayer (AI prompt management platform, US)

> Summary: Customers’ AI provider API keys stolen, account and workspace data accessed, service shut permanently. Flaw in the custom provider integration, then privilege gain with a compromised GitHub token.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-PROMPTLAYER |
| Target | PromptLayer (AI prompt management platform, US) |
| Category | Overseas |
| Occurred | 12.18 |
| Disclosed | 12.19 |
| Type | Data leak |
| Damage | Customers’ AI provider API keys stolen, account and workspace data accessed, service shut permanently |
| Cause | Flaw in the custom provider integration, then privilege gain with a compromised GitHub token |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.18–12.19: API keys for outside AI providers stored by customers were stolen. [Official]
- The company told customers to rotate keys on 12.19 and to revoke all keys on 12.20. On 12.22 it issued an incident report and said the dashboard and API will stay offline for good. [Official]
- The number of affected customers was not given. [Reported]

## 2. Attack Techniques

- The initial access is assessed to be a flaw in the custom provider integration. An over-privileged service account let the attacker reach production secrets. [Reported] ([The Hacker News, ThreatsDay (PromptLayer item) (2026.12.24)](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html))
- On 12.19 the attacker used a compromised GitHub token to gain infrastructure rights and made copies of the production database. [Reported] ([The Hacker News, ThreatsDay (PromptLayer item) (2026.12.24)](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html))
- Where we looked: PromptLayer website notice, The Hacker News, RuntimeWire. The full incident report was not read.

## 3. Prevention Checkpoints

- **Customers:** Revoke at each AI provider every API key ever stored in PromptLayer and check usage and billing.
- **Middleware services:** Hand over only dedicated keys with spending caps and source restrictions.

## References

- PromptLayer, Security incident notice (2026.12.22): https://www.promptlayer.com/
- The Hacker News, ThreatsDay (PromptLayer item) (2026.12.24): https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html
- RuntimeWire, PromptLayer takes its dashboard and API offline (2026.12.20): https://runtimewire.com/article/promptlayer-security-incident-api-outage-key-rotation

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
