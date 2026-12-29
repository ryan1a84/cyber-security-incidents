# [Incident Record] NEAR AI (AI inference and agent service, US)

> Summary: Names and emails of about 100 users, chat history of 18 agents, API keys of two customers. Remote code execution flaw in the SGLang inference engine.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-NEAR-AI |
| Target | NEAR AI (AI inference and agent service, US) |
| Category | Overseas |
| Occurred | 11.8 |
| Disclosed | 11.09 |
| Type | Vulnerability exploitation |
| Damage | Names and emails of about 100 users, chat history of 18 agents, API keys of two customers |
| Cause | Remote code execution flaw in the SGLang inference engine |
| Impact Scale | Small |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 11.8: one inference server was breached, and the attacker went on to an internal system behind the discontinued Private Chat service. Some records include plan and balance. [Reported]
- Requests being processed on that server that day, incl. confidential mode, could be seen by the attacker. The company saw no sign that stored chats or files were accessed. [Reported]
- The company published an incident report on 11.9 and contacted affected users. [Reported]

## 2. Attack Techniques

- The attacker came in through a remote code execution flaw in the open-source inference engine SGLang. [Reported] ([The Block, NEAR AI says SGLang vulnerability exposed user account details (2026.11.10)](https://theblock.co/news/defi/2026-11-10-near-ai-security-breach-437002))
- No CVE number existed at the time, and the company reported the flaw to the project, which suggests a zero-day. [Inferred] ([Daily Security Review, SGLang RCE flaw exploited to breach NEAR AI (2026.11.11)](https://dailysecurityreview.com/resources/sglang-rce-flaw-exploited-to-breach-near-ai-18-agents-exposed/))
- Where we looked: The Block, ForkLog, Daily Security Review. The company’s own report was not read.

## 3. Prevention Checkpoints

- **Inference engine:** Keep inference servers off the open internet and block their traffic to internal systems.
- **Retired services:** Remove user data and internal systems when a service ends.

## References

- The Block, NEAR AI says SGLang vulnerability exposed user account details (2026.11.10): https://theblock.co/news/defi/2026-11-10-near-ai-security-breach-437002
- ForkLog, NEAR AI reports data breach affecting around 100 users (2026.11.10): https://forklog.com/en/near-ai-reports-data-breach-affecting-around-100-users-after-ai-server-hack/
- Daily Security Review, SGLang RCE flaw exploited to breach NEAR AI (2026.11.11): https://dailysecurityreview.com/resources/sglang-rce-flaw-exploited-to-breach-near-ai-18-agents-exposed/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
