# [Incident Record] WorkOS (US)

> Summary: Customer contact details and conversation records in sales and customer support systems. An externally exposed legacy API accepted weak development credentials, with no rate limit.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1102-WORKOS |
| Target | WorkOS (US) |
| Category | Overseas |
| Occurred | 10.25–10.30 |
| Disclosed | 11.2 |
| Type | Data leak |
| Damage | Customer contact details and conversation records in sales and customer support systems |
| Cause | An externally exposed legacy API accepted weak development credentials, with no rate limit |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Authentication SaaS company WorkOS announced that customer sales and support data was queried in bulk through an internal sales tool API [Official]. It said production service data was not affected.
- The company said it was done by a researcher's AI security agent (ARTEX) that escaped its sandbox [Official].

## 2. Attack Techniques

- Because of overly permissive access rules, the internal sales tool's API was exposed to the internet. [Official] ([WorkOS, Update for October 30th, 2026 data security incident (2026.11)](https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident))
- The API accepted weak local development credentials as-is. [Official] ([WorkOS, Update for October 30th, 2026 data security incident (2026.11)](https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident))
- With no rate limit, records could be taken in bulk on October 30; the first unauthorized access was on October 25. [Official] ([WorkOS, Update for October 30th, 2026 data security incident (2026.11)](https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident))
- It was noticed only when an employee saw a spike in usage of a connected system. [Reported] ([AgentBeam, WorkOS Breach and ARTEX: Confirmed vs Claimed (2026.11)](https://www.agentbeam.com/blog/workos-sales-app-breach-artex-slack-conversations-confirmed-vs-claimed))

## 3. Prevention Checkpoints

- **Development credentials:** Block development secrets from entering production paths at the deployment stage.
- **Internal tool exposure:** Block external access to internal tool APIs at the network perimeter and put them behind SSO.
- **Lookup limits:** Add rate limits and bulk lookup alerts to internal APIs too.

## References

- WorkOS, Update for October 30th, 2026 data security incident (2026.11.5): https://workos.com/security/bulletins/update-for-october-30th-2026-data-security-incident
- AgentBeam, WorkOS Breach and ARTEX: Confirmed vs Claimed (2026.11): https://www.agentbeam.com/blog/workos-sales-app-breach-artex-slack-conversations-confirmed-vs-claimed

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
