# [Incident Record] TeamUpdraft customer DB → WordPress sites backdoored with UpdraftCentral keys (multiple countries)

> Summary: Remote management keys stolen from the UpdraftPlus developer's customer DB, used to install admin accounts and backdoors on WordPress sites. Developer intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1019-TEAMUPDRAFT-UPDRAFTCENTRAL |
| Target | TeamUpdraft customer DB → WordPress sites backdoored with UpdraftCentral keys (multiple countries) |
| Category | Overseas |
| Occurred | 10.17 |
| Disclosed | 10.19 |
| Type | Supply chain |
| Damage | Remote management keys stolen; up to about 400,000 sites exposed, 99 backdoor plugins |
| Cause | Remote management connection keys stolen and abused via breach of developer's site |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- TeamUpdraft, developer of the WordPress backup plugin UpdraftPlus, announced unauthorized access to teamupdraft.com over the weekend of October 17–18 [Official].
- It believes the customer DB containing customer and payment data, order history, password hashes, two-step authentication settings, and UpdraftCentral, UpdraftVault and UpdraftClone connection keys was accessed [Official].
- About 10% of UpdraftPlus sites use UpdraftCentral/Migrator keys, exposing up to about 400,000 sites, and Patchstack identified more than 99 backdoor plugins [Reported].

## 2. Attack Techniques

- How the attacker got into the TeamUpdraft site has not been disclosed. [Reported] ([BleepingComputer, Stolen UpdraftCentral keys used to backdoor WordPress sites (2026.10.20)](https://bleepingcomputer.com/news/security/stolen-updraftcentral-keys-used-to-backdoor-wordpress-sites))
- From October 18 the attacker used the stolen connection keys to send signed commands over the UpdraftCentral remote management channel and execute code on connected sites. [Reported] ([BleepingComputer, Stolen UpdraftCentral keys used to backdoor WordPress sites (2026.10.20)](https://bleepingcomputer.com/news/security/stolen-updraftcentral-keys-used-to-backdoor-wordpress-sites))
- The backdoor plugins were disguised as maintenance tools such as 'Site Health Cache'. Depending on the variant, they created a full administrator, or an account that is listed as an Editor but has the extra `manage_options` and `install_plugins` capabilities. [Reported] ([Patchstack, UpdraftCentral key compromise used to plant WordPress backdoors (2026.10.19)](https://patchstack.com/articles/updraftcentral-key-compromise-wordpress-backdoors/), [Nethemba, UpdraftCentral backdoor analysis (2026.10.19)](https://nethemba.com/updraftcentral-backdoor-analysis/))
- The 1.26.12 update intended to delete cloud keys failed to do so because of a bug, so 1.26.13 was released. [Reported] ([BleepingComputer, Stolen UpdraftCentral keys used to backdoor WordPress sites (2026.10.20)](https://bleepingcomputer.com/news/security/stolen-updraftcentral-keys-used-to-backdoor-wordpress-sites))

## 3. Prevention Checkpoints

- **Remote management keys:** Rotate site connection keys given to external remote management services periodically, and disconnect unused connections.
- **Catch it earlier:** Receive alerts on creation of WordPress admin accounts, extra capabilities added to Editor accounts, and installation of new plugins.
- **Supplier breach response:** Have a procedure to immediately revoke connection keys and rotate credentials when a supplier announces a breach.

## References

- BleepingComputer, Stolen UpdraftCentral keys used to backdoor WordPress sites (2026.10.20): https://bleepingcomputer.com/news/security/stolen-updraftcentral-keys-used-to-backdoor-wordpress-sites
- Patchstack, UpdraftCentral key compromise used to plant WordPress backdoors (2026.10.19): https://patchstack.com/articles/updraftcentral-key-compromise-wordpress-backdoors/
- Nethemba, UpdraftCentral backdoor analysis (2026.10.19): https://nethemba.com/updraftcentral-backdoor-analysis/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
