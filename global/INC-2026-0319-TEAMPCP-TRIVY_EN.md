# [Incident Record] TeamPCP Trivy / GitHub Actions Supply Chain Attack (multiple countries)

> Summary: Distribution artifacts of the vulnerability scanner Trivy poisoned, stealing CI secrets wherever it ran. Led to a compromise at the European Commission.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0319-TEAMPCP-TRIVY |
| Target | TeamPCP Trivy / GitHub Actions supply chain attack (multiple countries) |
| Category | Overseas |
| Occurred | 2.27 |
| Disclosed | 3.19 |
| Type | Supply chain |
| Damage | Trivy binaries, GitHub Actions and Docker images tampered with; CI secrets stolen |
| Cause | Reuse of tokens left behind by incomplete credential rotation |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Aqua Security announced on March 19–20 that the distribution path of the open-source vulnerability scanner Trivy had been poisoned [Official].
- Most trivy-action tags, all setup-trivy tags, the Trivy v0.69.4 binary and the March 22 Docker Hub image were replaced with malicious versions [Official].
- AWS keys stolen in this attack led to a compromise of the European Commission, and the same group was reported to have poisoned npm, PyPI and OpenVSX packages as well [Reported].

## 2. Attack Techniques

- In late February, the attacker exploited a misconfiguration in Trivy's GitHub Actions environment to steal a privileged token. [Official] ([Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3)](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/))
- The first incident was disclosed on March 1 and credentials were rotated, but the rotation was incomplete, leaving the attacker with access. [Official] ([Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3)](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/))
- On March 19, the attacker used the stolen aqua-bot account to force-push version tags to malicious commits and distribute malicious binaries. [Official] ([Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3)](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/))
- The malware encrypted cloud credentials, SSH keys, Kubernetes tokens, npm tokens and more, and sent them to a look-alike domain. [Official] ([Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3)](https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/))
- CERT-EU said the key used in the European Commission AWS compromise was stolen in this attack. [Official] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))

## 3. Prevention Checkpoints

- **Pin Actions:** Pin external GitHub Actions to full commit SHAs, not tags.
- **Rotation after an incident:** After the first incident, revoke every bot and CI account token without exception and verify no access remains.
- **Minimize CI secrets:** Keep only short-lived credentials in pipelines, and rotate every secret reachable during the period the poisoned tool ran.

## References

- Aqua Security, Trivy Supply Chain Attack: What You Need to Know (2026.3.22~4.1): https://www.aquasec.com/blog/trivy-supply-chain-attack-what-you-need-to-know/
- BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4.3): https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
