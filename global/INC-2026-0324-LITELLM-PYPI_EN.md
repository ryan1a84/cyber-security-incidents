# [Incident Record] LiteLLM PyPI package tampering (TeamPCP, multiple countries)

> Summary: An infostealer was planted in and distributed with an AI library downloaded 3.4 million times a day. Downstream/chain impact of the Trivy breach.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0324-LITELLM-PYPI |
| Target | LiteLLM PyPI package tampering (TeamPCP, multiple countries) |
| Category | Overseas |
| Occurred | 3.24 |
| Disclosed | 3.24 |
| Type | Supply chain |
| Damage | Malicious 1.82.7 and 1.82.8 distributed; cloud, SSH and K8s credentials stolen |
| Cause | PyPI publishing rights taken through TeamPCP's chain of breaches |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- PyPI packages 1.82.7 and 1.82.8 of the AI model gateway library LiteLLM were distributed with malware on March 24 and then removed [Reported].
- It was reported as downstream/chain impact following TeamPCP's Trivy supply chain breach [Reported].

## 2. Attack Techniques

- 1.82.7 executed the payload at import time, and 1.82.8 every time Python started, via the litellm_init.pth file. [Reported] ([BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3)](https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/))
- The payload collected SSH keys, AWS/GCP/Azure credentials, Kubernetes tokens, .env files, CI/CD secrets and wallet information and sent them to an attacker domain. [Reported] ([BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3)](https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/))
- It tried to spread laterally by launching privileged pods on Kubernetes nodes, and planted a systemd service disguised as "System Telemetry Service". [Reported] ([BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3)](https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/))
- How the PyPI publishing credentials were obtained was not confirmed; an external source mentioned about 500,000 data leaks, but this was not verified. [Reported] ([BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3)](https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/))

## 3. Prevention Checkpoints

- **Publishing credentials:** Switch package publishing from long-lived API tokens to Trusted Publishing (OIDC), and immediately revoke tokens connected to CI tools known to be compromised. (based on inferred path)
- **Dependency pinning:** Install only hash-pinned (locked) versions in production, and adopt new versions with a delay.
- **Damage reduction:** Rotate all secrets on servers where an infected version ran, and look for unfamiliar pods in the kube-system namespace.

## References

- BleepingComputer, Popular LiteLLM PyPI package backdoored to steal credentials, auth tokens (2026.3.24): https://www.bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
