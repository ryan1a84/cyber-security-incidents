# [Incident Record] European Commission Europa hosting (EU, Belgium)

> Summary: About 340GB exfiltrated from the EU web hosting AWS environment, up to 71 institutions. The starting point was an admin-privilege key stolen in the Trivy supply chain attack.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0327-EUROPEAN-COMMISSION |
| Target | European Commission Europa hosting (EU, Belgium) |
| Category | Overseas |
| Occurred | 3.10 |
| Disclosed | 3.27 |
| Type | Data leak |
| Damage | About 340GB exfiltrated from the AWS environment, up to 71 EU institutions affected |
| Cause | Use of an AWS API key stolen in the Trivy supply chain attack |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The European Commission disclosed a breach of its Amazon cloud environment on March 27 [Official].
- CERT-EU attributed it to TeamPCP and said 42 internal clients using Europa web hosting and 29 or more other EU institutions were within the impact scope [Official].
- ShinyHunters published the data on March 28 [Reported].

## 2. Attack Techniques

- The attacker used an AWS API key, stolen in the Trivy supply chain attack, that could also manage other AWS accounts. [Official] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))
- The attacker found additional secrets with TruffleHog and evaded detection by attaching new access keys to existing users. [Official] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))
- The security operations center only noticed on March 24, and tens of thousands of files containing names, emails and email bodies were exfiltrated. [Official] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))
- The intrusion was reported as March 10, but this conflicts with the statement 'detected 5 days after intrusion', so the exact date is uncertain. [Inferred] ([BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4)](https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/))

## 3. Prevention Checkpoints

- **CI secrets:** Do not keep broadly privileged cloud keys in pipelines where external tools such as security scanners run; switch to short-lived credentials (OIDC).
- **Key creation detection:** Raise immediate alerts on events where new access keys are attached to existing users.
- **Supply chain incident response:** When a notice says a tool you use was compromised, rotate all secrets that tool could reach.

## References

- BleepingComputer, CERT-EU: European Commission hack exposes data of 30 EU entities (2026.4.3): https://www.bleepingcomputer.com/news/security/cert-eu-european-commission-hack-exposes-data-of-30-eu-entities/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
