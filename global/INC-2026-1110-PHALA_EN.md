# [Incident Record] Phala (confidential computing AI cloud, Singapore)

> Summary: 152,092 AI requests at risk; key management root key and app keys stolen. Default Grafana admin password and an unauthenticated VM manager.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1110-PHALA |
| Target | Phala (confidential computing AI cloud, Singapore) |
| Category | Overseas |
| Occurred | 10.21 |
| Disclosed | 11.10 |
| Type | Data leak |
| Damage | 152,092 AI requests at risk; key management root key and app keys stolen |
| Cause | Default Grafana admin password and an unauthenticated VM manager |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 10.21–11.1: a rootkit on the DeepSeek V4 Flash inference server read the bodies of requests sent through OpenRouter. The 152,092 figure is requests at risk; how many were read is unknown. [Official]
- 11.5: the same attacker obtained the root key of the legacy key management system. It was replaced on 11.6. Owners of 509 apps must move their protected assets themselves. [Official]
- The company did not detect the attacks itself; a customer and an outside researcher reported them. It published a preliminary report on 11.10 and the final one on 11.23. [Official]
- Separately, on 5.31–6.1 about 100 customer virtual machines were modified through a cloud API that lacked ownership checks. [Official]

## 2. Attack Techniques

- October: the attacker logged in to an experimental Grafana with the default admin password, then reached the host’s VM manager, which had no authentication. [Official] ([Phala, November Detailed Incident Report (2026.11.23)](https://phala.com/posts/phala-november-detailed-incident-report))
- November: a legacy gateway that accepted route changes without authentication led to the VM manager on another server. [Official] ([Phala, November Detailed Incident Report (2026.11.23)](https://phala.com/posts/phala-november-detailed-incident-report))
- The trusted execution environment (TEE) hardware was not broken. The company blamed configuration and access control. [Official] ([Phala, November Detailed Incident Report (2026.11.23)](https://phala.com/posts/phala-november-detailed-incident-report))
- Where we looked: Phala preliminary and final reports, May incident report, BleepingComputer.

## 3. Prevention Checkpoints

- **Test servers:** Change default passwords on test monitoring tools too, and keep them off the internet.
- **Internal management:** Require authentication even for requests from the loopback address.

## References

- Phala, November Detailed Incident Report (2026.11.23): https://phala.com/posts/phala-november-detailed-incident-report
- Phala, November Preliminary Incident Report (2026.11.10): https://phala.com/posts/phala-november-preliminary-incident-report
- Phala, Post-Mortem: Cloud API Authorization Vulnerability (2026.06): https://status.phala.network/incident/915228

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
