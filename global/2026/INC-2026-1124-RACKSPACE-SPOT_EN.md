# [Incident Record] Rackspace Spot (Kubernetes platform, US)

> Summary: Customer Kubernetes clusters accessed and secrets viewed, platform shut down. Part of the Spot platform accessed with stolen credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-RACKSPACE-SPOT |
| Target | Rackspace Spot (Kubernetes platform, US) |
| Category | Overseas |
| Occurred | 11.17 (confirmed 11.18 via customer report) |
| Disclosed | 11.24 |
| Type | Cloud breach |
| Damage | Customer Kubernetes clusters accessed and secrets viewed, platform shut down |
| Cause | Part of the Spot platform accessed with stolen credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Rackspace confirmed that part of the Spot platform and customer Kubernetes clusters were breached using stolen credentials [Official].
- It blocked and then restored management console access, but decided to shut down the Spot service on December 8 [Official].

## 2. Attack Techniques

- The attacker created unauthorized workloads, read Kubernetes Secrets and enumerated nodes and storage volumes. [Official] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- Since storage volume files may also have been accessed, customers were advised to treat API and refresh tokens, kubeconfig and stored secrets as exposed. [Official] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))
- It learned of the intrusion from a customer report on November 18 and said the environment is separate from core infrastructure. [Official] ([BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11)](https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535))

## 3. Prevention Checkpoints

- **Platform credentials:** Require MFA and short expiry on operational credentials that manage customer clusters.
- **Workload monitoring:** Alert immediately when new workloads or bulk Secret queries appear in customer clusters.
- **Customer keys:** Make it possible to invalidate customer tokens and kubeconfigs all at once in a breach.

## References

- BankInfoSecurity, Breach Roundup: OpenRouter Suspends AI Providers Over Leaks (2026.11.26): https://www.bankinfosecurity.com/breach-roundup-openrouter-suspends-ai-providers-over-leaks-a-33535
- Cyber Management Alliance, November 2026: Major Cyber Attacks, Data Breaches, Ransomware Attacks (2026.12): https://www.cm-alliance.com/cybersecurity-blog/cyber-attacks-breaches-ransomware-november-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
