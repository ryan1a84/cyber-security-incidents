# [Incident Record] Ansible Galaxy (official automation code registry, Red Hat, US)

> Summary: Production DB password, AWS keys and 62 GitHub tokens exposed; registry offline. Zero-day in upload documentation step ran code on servers.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1228-ANSIBLE-GALAXY |
| Target | Ansible Galaxy (official automation code registry, Red Hat, US) |
| Category | Overseas |
| Occurred | 12.7 |
| Disclosed | 12.28 |
| Type | Supply chain |
| Damage | Production DB password, AWS keys and 62 GitHub tokens exposed; registry offline |
| Cause | Zero-day in upload documentation step ran code on servers |
| Impact Scale | Large |
| Attack Cost | High |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.7: The attacker uploaded six collections that ran code on the servers. [Reported]
- 12.26: Security firm Lava found and reported it, and the registry went offline. The Ansible Community team confirmed the incident on 12.28. [Reported]
- StepSecurity reviewed 1,026 versions from 12.7 to 12.26 and found no tampering. Some files could not be checked. [Reported]

## 2. Attack Techniques

- Code ran in the ansible-doc step that builds docs for uploads. Error output went to a public log and exposed secrets. [Reported] ([Lava, Ansible Galaxy breach technical details (2026.12.29)](https://lava.security/blog/ansible-galaxy-zero-day-breach))
- Private Automation Hub and Galaxy NG use the same component and may be at risk. [Reported] ([Lava, Ansible Galaxy breach technical details (2026.12.29)](https://lava.security/blog/ansible-galaxy-zero-day-breach))
- Where we looked: Lava analysis, SecurityWeek, HOL. Red Hat has not published a root cause.

## 3. Prevention Checkpoints

- **Users:** Compare collections downloaded since 12.7 with earlier hashes and replace linked GitHub tokens.
- **Registry operators:** Process uploads in isolation with no secrets present.

## References

- Lava, Ansible Galaxy breach technical details (2026.12.29): https://lava.security/blog/ansible-galaxy-zero-day-breach
- SecurityWeek, Red Hat Investigating Ansible Galaxy Hack (2026.12.29): https://www.securityweek.com/red-hat-investigating-ansible-galaxy-hack/
- HOL, Ansible Galaxy breach and collection checks (2026.12.29): https://hol.org/blog/ansible-galaxy-compromise

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
