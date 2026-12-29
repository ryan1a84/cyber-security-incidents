# [Incident Record] TanStack / Nx Console supply chain chain attack (TeamPCP, multiple countries)

> Summary: A chain attack that spread from infection of 84 versions of npm packages to leaks of GitHub and Grafana internal code.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0511-TANSTACK-SUPPLY-CHAIN |
| Target | TanStack / Nx Console supply chain chain attack (TeamPCP, multiple countries) |
| Category | Overseas |
| Occurred | Around 5.11 |
| Disclosed | 5.11 |
| Type | Supply chain |
| Damage | 42 npm packages infected; about 3,800 GitHub internal repositories leaked |
| Cause | Publishing token stolen via CI cache poisoning; developer tokens abused in a chain |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The 'Mini Shai-Hulud' attack, which TeamPCP started around May 11 by poisoning TanStack npm packages, spread via developer tokens to the Nx Console extension, GitHub and Grafana Labs [Reported]. Mistral AI, UiPath and OpenSearch packages were also infected [Reported].
- Knock-on damage: Mistral AI said tampered SDK versions were on npm and PyPI for a few hours on 5.11–5.12 and that one developer device was involved. It reported no impact on its service infrastructure. [Official] ([Mistral AI, MAI-2026-002 (2026.05.14)](https://docs.mistral.ai/resources/security-advisories/MAI-2026-002.md))

## 2. Attack Techniques

- The attacker forked the TanStack repository, opened a PR, and poisoned the pnpm cache used for releases via a workflow running on pull_request_target. [Reported] ([ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05)](https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack))
- It extracted a GitHub Actions OIDC token from runner memory and published 84 versions of 42 packages via the trusted publisher relationship; no npm token was needed. [Reported] ([ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05)](https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack))
- Using an Nx developer token stolen here, it published Nx Console VS Code extension 18.95.0, which was taken down after about 39 minutes. [Reported] ([ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05)](https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack))
- GitHub confirmed that a GitHub employee's PC ran this extension, leading to the leak of about 3,800 internal repositories. [Official] ([ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05)](https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack))
- Grafana rotated tokens en masse on May 11 but missed one, so code was leaked; it received an extortion demand on May 16 and refused. [Official] ([Cybersecurity Dive, Grafana Labs links GitHub environment breach to TanStack npm supply chain attack (2026.05.21)](https://www.cybersecuritydive.com/news/grafana-labs-github-environment-breach-tanstack-npm-supply-chain/820866/))
- Grafana said customer production systems and repositories were not affected. [Official] ([Cybersecurity Dive, Grafana Labs links GitHub environment breach to TanStack npm supply chain attack (2026.05.21)](https://www.cybersecuritydive.com/news/grafana-labs-github-environment-breach-tanstack-npm-supply-chain/820866/))

## 3. Prevention Checkpoints

- **CI workflows:** Do not run external PR code in pull_request_target workflows, and do not share caches with release jobs.
- **Token rotation:** Manage repository and CI tokens as an inventory so that all are rotated without omission when a compromise is suspected, and check usage history after rotation.
- **Developer PCs:** Restrict IDE extension installation to an allowlist and delay adoption of new versions.

## References

- Cybersecurity Dive, Grafana Labs links GitHub environment breach to TanStack npm supply chain attack (2026.05.21): https://www.cybersecuritydive.com/news/grafana-labs-github-environment-breach-tanstack-npm-supply-chain/820866/
- ThreatLocker, How Mini Shai-Hulud worm moved through supply chain (2026.05): https://www.threatlocker.com/blog/how-mini-shai-hulud-worm-moved-through-supply-chain-impacting-github-nx-console-tanstack
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/
- Mistral AI, MAI-2026-002 TanStack supply chain attack advisory (2026.05.14): https://docs.mistral.ai/resources/security-advisories/MAI-2026-002.md

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
