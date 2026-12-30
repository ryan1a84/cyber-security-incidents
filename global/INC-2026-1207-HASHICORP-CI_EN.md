# [Incident Record] HashiCorp CI Bot Accounts (US)

> Summary: Internal CI automation credentials exposed; the company found no evidence of signing key theft or malicious releases. Two CI bot accounts taken over; how is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-HASHICORP-CI |
| Target | HashiCorp CI bot accounts (US) |
| Category | Overseas |
| Occurred | 12.5 |
| Disclosed | 12.7 |
| Type | Supply chain |
| Damage | Internal CI automation credentials exposed; no evidence of signing key theft or malicious releases |
| Cause | Two CI bot accounts taken over; how is undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- On December 5, two HashiCorp GitHub bot accounts pushed branches containing secret-stealing workflows to 12 repositories [Reported].
- On December 7, Aikido Security assessed that the attacker obtained production and staging release keys, signing service credentials, and Artifactory, Terraform Registry, GitHub and Vercel tokens [Reported]. After its investigation, HashiCorp said it found no evidence that signing keys were exfiltrated and no unauthorized release signing from December 4 to 12 (Dec 15) [Official].
- There was no sign of malicious code reaching default branches, releases or distribution sites [Reported].
- On December 9 unauthorized access was also found in HCP Terraform; the service was suspended and restored on December 15. API tokens of a small subset of customer organizations showed potential misuse, but the company found no evidence that customer data was accessed through a compromise of the platform (Dec 17) [Official].

## 2. Attack Techniques

- The attacker put malicious workflows in temporary branches and ran test jobs via PRs to extract CI secrets, then deleted the branches and closed the PRs. [Reported] ([BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7)](https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software))
- Secrets were encoded and left in public job logs to evade GitHub's secret masking. [Reported] ([BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7)](https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software))
- How the bot accounts were taken over was not disclosed. The company said only that internal automation credentials were exposed, and later removed all bots from its GitHub organization. [Official] ([HashiCorp, HCSEC-2026-64 Security Update Regarding HashiCorp CI Systems (2026.12.7, 12.17 update)](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-17-2026/78844))

## 3. Prevention Checkpoints

- **Bot accounts:** Switch CI bot account tokens to short lifetimes and keep PR test jobs from reaching release secrets. (based on inferred path)
- **Separate signing keys:** Perform release signing only in a separate signing service and keep no keys in CI.
- **User side:** Even if signatures are valid, do not trust immediately; pin versions and wait for a credential rotation notice.

## References

- BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7): https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software
- HashiCorp, HCSEC-2026-64 Security Update Regarding HashiCorp CI Systems (2026.12.7, 12.17 update): https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-17-2026/78844

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
