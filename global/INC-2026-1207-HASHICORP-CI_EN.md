# [Incident Record] HashiCorp CI Bot Accounts (US)

> Summary: Many release signing keys and tokens leaked; no malicious release confirmed. Two CI bot accounts taken over; how is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-HASHICORP-CI |
| Target | HashiCorp CI bot accounts (US) |
| Category | Overseas |
| Occurred | 12.5 |
| Disclosed | 12.7 |
| Type | Supply chain |
| Damage | Many release signing keys and tokens leaked; no malicious release confirmed |
| Cause | Two CI bot accounts taken over; how is undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Distribution integrity |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On December 5, two HashiCorp GitHub bot accounts pushed branches containing secret-stealing workflows to 12 repositories [Reported].
- Aikido Security reported it on December 7 and assessed that the attacker obtained production and staging release keys, signing service credentials, and Artifactory, Terraform Registry, GitHub and Vercel tokens [Reported].
- There was no sign of malicious code reaching default branches, releases or distribution sites [Reported].

## 2. Attack Techniques

- The attacker put malicious workflows in temporary branches and ran test jobs via PRs to extract CI secrets, then deleted the branches and closed the PRs. [Reported] ([BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7)](https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software))
- Secrets were encoded and left in public job logs to evade GitHub's secret masking. [Reported] ([BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7)](https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software))
- How the bot accounts were taken over was not disclosed, and as of the article there was no official announcement from HashiCorp or IBM. [Reported] ([BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7)](https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software))

## 3. Prevention Checkpoints

- **Bot accounts:** Switch CI bot account tokens to short lifetimes and keep PR test jobs from reaching release secrets. (based on inferred path)
- **Separate signing keys:** Perform release signing only in a separate signing service and keep no keys in CI.
- **User side:** Even if signatures are valid, do not trust immediately; pin versions and wait for a credential rotation notice.

## References

- BleepingComputer, HashiCorp GitHub breach exposes keys used to publish software (2026.12.7): https://bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
