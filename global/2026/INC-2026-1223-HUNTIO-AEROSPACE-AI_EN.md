# [Incident Record] AI-assisted campaign against aerospace and defense firms (USA, Europe)

> Summary: 130+ firms targeted, admin access on 138 Artifactory servers. AI agents attacking package repositories and exposed services.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1223-HUNTIO-AEROSPACE-AI |
| Target | AI-assisted campaign against aerospace and defense firms (USA, Europe) |
| Category | Overseas |
| Occurred | 2026.7 to 11 |
| Disclosed | 12.21 |
| Type | Intrusion campaign |
| Damage | 130+ firms targeted, admin access on 138 Artifactory servers |
| Cause | AI agents attacking package repositories and exposed services |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Hunt.io analyzed about 30,000 files on four exposed attacker servers and described attacks aimed at more than 130 aerospace and defense organizations in the US and Europe. [Reported]
- The attackers tested about 320 JFrog Artifactory servers and gained admin access on 138. Command execution was recorded on dozens, including one at a European aerospace manufacturer. [Reported]
- Chinese-language material on all four servers suggests a Chinese-speaking operator, but Hunt.io did not name a group. [Inferred]

## 2. Attack Techniques

- Reconnaissance, exploitation, probing of AI services and collection were split across servers, with agents on DeepSeek and Grok models running most steps. [Reported] ([SecurityWeek, AI-Assisted Campaign Targets Aerospace and Defense Firms in US, Europe (2026.12)](https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/))
- A human only set target lists and scope. The report does not say how Artifactory admin access was obtained. [Reported] ([SecurityWeek, AI-Assisted Campaign Targets Aerospace and Defense Firms in US, Europe (2026.12)](https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/))
- The mass Artifactory sweep took place on July 30 and 31. The figures of 320 tested and 138 with admin access come from the operator's own report. [Reported] ([Hunt.io, Autonomous AI Agents Targeted 130+ US and European Aerospace & Defense Suppliers (2026.12.21)](https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers))
- Where we looked: Hunt.io analysis, SecurityWeek.

## 3. Prevention Checkpoints

- **Keep repositories internal:** Keep Artifactory and similar repositories off the internet and disable default accounts and anonymous access. (based on inferred path)
- **Check internal AI tools:** Find internal AI tools such as Open WebUI that answer from the internet and put them behind SSO.

## References

- SecurityWeek, AI-Assisted Campaign Targets Aerospace and Defense Firms in US, Europe (2026.12.23): https://www.securityweek.com/ai-assisted-campaign-targets-aerospace-and-defense-firms-in-us-europe/
- Hunt.io, Autonomous AI Agents Targeted 130+ US and European Aerospace & Defense Suppliers (2026.12.21): https://hunt.io/blog/ai-agents-targeting-aerospace-defense-suppliers

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
