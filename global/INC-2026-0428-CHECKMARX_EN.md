# [Incident Record] Checkmarx KICS second tampering / Bitwarden CLI npm (Israel)

> Summary: Re-intrusion with credentials that were not cleaned up; KICS and extensions tampered again and Bitwarden CLI npm infected. A Jenkins plugin was also tampered with in May.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0428-CHECKMARX |
| Target | Checkmarx KICS second tampering / Bitwarden CLI npm (Israel) |
| Category | Overseas |
| Occurred | 4.22 |
| Disclosed | 4.22 |
| Type | Supply chain |
| Damage | KICS Docker images, extensions and Jenkins plugin tampered, GitHub repository data stolen |
| Cause | Re-intrusion into GitHub with credentials stolen in the Trivy incident |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Credentials stolen in the March Trivy supply chain incident led to a breach of Checkmarx's GitHub environment, and on April 22, in a second wave, the KICS Docker image, GitHub Action, and VS Code extension were tampered with again [Official]. In the process, the Bitwarden CLI npm package was also infected [Reported]. Socket disclosed the second wave and the company informed customers the same day.

## 2. Attack Techniques

- Using credentials stolen in the March 23 Trivy incident, the attacker entered Checkmarx's GitHub, tampered with 2 OpenVSX plugins and 2 GitHub Actions workflows, and repointed dozens of Action version tags to malware. [Reported] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))
- The company replaced credentials, but the attacker maintained or regained access and on April 22 distributed second-stage malware via the KICS DockerHub image, GitHub Action, and VS Code extension. [Reported] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))
- The second attack led to infection of the Bitwarden CLI npm package. [Reported] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))
- On April 28 the company confirmed that data was exfiltrated from its GitHub repositories on March 30. [Official] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))
- On May 9, using access obtained in the March incident, the attacker published a tampered Jenkins AST plugin (2026.5.09) to the Jenkins Marketplace, where it stayed available until May 10. [Official] ([Checkmarx, Update: Ongoing Checkmarx Supply Chain Security Incident (2026.7.6 update)](https://checkmarx.com/blog/checkmarx-security-update-april-22/))
- Lapsus$ published 96GB of data said to contain source code, an employee DB, and API keys. [Claimed] ([SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29)](https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/))

## 3. Prevention Checkpoints

- **CI/CD credentials:** After an incident, revoke all tokens and keys and re-check remaining access paths (app installations, deploy keys).
- **Distribution integrity:** Pin Actions to commit hashes instead of tags, and require signature verification for image and extension distribution.
- **Reducing damage:** Minimize secrets on developer PCs and CI runners and monitor outbound transfers.

## References

- SecurityWeek, Checkmarx Confirms Data Stolen in Supply Chain Attack (2026.4.29): https://www.securityweek.com/checkmarx-confirms-data-stolen-in-supply-chain-attack/
- Checkmarx, Update: Ongoing Checkmarx Supply Chain Security Incident (2026.7.6 update): https://checkmarx.com/blog/checkmarx-security-update-april-22/
- Socket, Malicious Checkmarx Artifacts Found in Official KICS Docker Repository and Code Extensions (2026.4.22): https://socket.dev/blog/checkmarx-supply-chain-compromise

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
