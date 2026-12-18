# [Incident Record] LiteLLM Supply Chain PyPI/Docker (Multiple Countries)

> Summary: Malicious 1.107.0 distributed on PyPI and Docker; download count undisclosed. Release pipeline taken over via stolen developer tokens.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1021-LITELLM-SUPPLY-CHAIN |
| Target | LiteLLM Supply Chain PyPI/Docker (Multiple Countries) |
| Category | Overseas |
| Occurred | 10.21 |
| Disclosed | 10.21 |
| Type | Supply chain |
| Damage | Malicious 1.107.0 distributed (about 1 hour 43 minutes on PyPI); download count undisclosed |
| Cause | Release pipeline taken over via stolen developer tokens; info-stealer malware |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1199 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On October 21, a malicious LiteLLM 1.107.0 release was distributed on PyPI, Docker Hub and GHCR [Official].
- It was exposed for about 1 hour 43 minutes on PyPI and about 2 hours 34 minutes on Docker Hub. The download count was not disclosed [Official].
- Customers of the enterprise-only registry were not affected [Official].

## 2. Attack Techniques

- The attacker held GitHub CLI credentials of 3 developers, used an organization owner token to disable branch protection, and then changed the release workflow. [Official] ([LiteLLM, Contained: Oct 21, 2026 LiteLLM release v1.107.0 Compromised (2026.10)](https://docs.litellm.ai/blog/security-incident-oct-21-2026))
- The tokens appear to have been extracted from logs of an internet-exposed internal LiteLLM deployment. How the attacker got into that deployment has not been confirmed. [Official] ([LiteLLM, Contained: Oct 21, 2026 LiteLLM release v1.107.0 Compromised (2026.10)](https://docs.litellm.ai/blog/security-incident-oct-21-2026))
- The build ran using a similarly named attacker repository (Berri-AI/litellm) as its source, and the workflow records were later deleted. [Official] ([LiteLLM, Contained: Oct 21, 2026 LiteLLM release v1.107.0 Compromised (2026.10)](https://docs.litellm.ai/blog/security-incident-oct-21-2026))
- The malicious package used cook.pth and sitecustomize.py to steal cloud and AI keys every time Python started, and fetched and ran remote code every hour. [Reported] ([BleepingComputer, LiteLLM release pipeline hacked to distribute info-stealer malware (2026.10.22)](https://www.bleepingcomputer.com/news/security/litellm-release-pipeline-hacked-to-distribute-info-stealer-malware/))

## 3. Prevention Checkpoints

- **Release permissions:** Keep deployment permissions minimal, and require separate approval for disabling branch protection and changing workflows.
- **Tokens in logs:** Mask tokens in response body logs and take internal deployments off the internet.
- **Package users:** Pin dependency versions and adopt new versions with a delay. If infected, rotate every key that could have been reached.

## References

- LiteLLM, Contained: Oct 21, 2026 LiteLLM release v1.107.0 Compromised (2026.10): https://docs.litellm.ai/blog/security-incident-oct-21-2026
- BleepingComputer, LiteLLM release pipeline hacked to distribute info-stealer malware (2026.10.22): https://www.bleepingcomputer.com/news/security/litellm-release-pipeline-hacked-to-distribute-info-stealer-malware/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
