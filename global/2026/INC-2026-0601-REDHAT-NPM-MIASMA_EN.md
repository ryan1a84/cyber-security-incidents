# [Incident Record] Red Hat npm packages (@redhat-cloud-services, Miasma worm, USA)

> Summary: Credential-stealing code in 96 versions of 32 packages. Employee GitHub account taken over, then trusted publishing abused.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0601-REDHAT-NPM-MIASMA |
| Target | Red Hat npm packages (@redhat-cloud-services, Miasma worm, USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.1 |
| Type | Supply chain |
| Damage | Backdoor in 32 packages / 96 versions, 117,000 weekly downloads |
| Cause | Employee GitHub account takeover, abuse of OIDC trusted publishing |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Code that steals developer credentials on install was inserted into 96 versions of 32 Red Hat `@redhat-cloud-services` npm packages [Reported].
- Red Hat said it was limited to packages for internal development tools and had no impact on customer/partner environments or production systems [Official].
- It is 'Miasma', a variant of Mini Shai-Hulud whose source TeamPCP published in May; 309 GitHub repositories were infected in the same campaign [Reported].

## 2. Attack Techniques

- Aikido analyzed that the attacker took over a Red Hat employee's GitHub account and inserted malicious commits into several repositories. [Reported] ([BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6)](https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/))
- The commits added GitHub Actions workflows that obtained short-lived OIDC tokens from GitHub and published backdoored versions via npm trusted publishing. [Reported] ([BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6)](https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/))
- A `preinstall` script ran a 4.2MB obfuscated `index.js` targeting GitHub Actions secrets, AWS/GCP/Azure keys, Vault/Kubernetes tokens, npm/PyPI tokens, SSH keys and `.env`. [Reported] ([BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6)](https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/))
- Red Hat did not answer questions about how the employee account was taken over. [Reported] ([BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6)](https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/))

## 3. Prevention Checkpoints

- **Publishing workflows:** Even with trusted publishing, allow changes to publishing workflow files only via protected branches and separate approval.
- **Developer accounts:** Enforce hardware-key-based two-step authentication and session/token expiry in the GitHub organization.
- **Install scripts:** Make `npm install --ignore-scripts` the default in internal builds and adopt new versions with a delay.

## References

- BleepingComputer, Red Hat npm packages compromised to steal developer credentials (2026.6.1): https://www.bleepingcomputer.com/news/security/red-hat-npm-packages-compromised-to-steal-developer-credentials/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
