# [Incident Record] Stadler Rail (Switzerland)

> Summary: A file exchange platform shared with vendors/partners was breached with stolen accounts, leaking technical documents. A CHF 10 million demand was refused.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0721-STADLER-RAIL |
| Target | Stadler Rail (Switzerland) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.21 |
| Type | Data leak |
| Damage | Vendor/partner technical documents leaked; CHF 10 million demanded |
| Cause | Account takeover on a file exchange platform shared with vendors/partners |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Swiss rolling stock manufacturer Stadler said a data exchange platform it shares with vendors/partners had been breached [Official]. Its own IT systems and production were not affected.
- The Everest group demanded CHF 10 million (about USD 12.3 million); the company refused to pay and filed a criminal complaint.
- It said what was stolen were technical documents owned by vendors/partners, with no significant personal information.

## 2. Attack Techniques

- In mid-July, the attacker intruded into the data exchange platform shared with vendors/partners and took their technical information. [Official] ([BleepingComputer, Swiss rail giant Stadler rejects $12.3M ransom demand after cyberattack (2026.07)](https://bleepingcomputer.com/news/security/swiss-rail-giant-stadler-rejects-123m-ransom-demand-after-cyberattack))
- Stolen platform login credentials were the intrusion path. [Reported] ([The Record, Stadler refuses Everest ransom demand (2026.07)](https://therecord.media/stadler-refuses-everest-ransom-demand))
- Check Point also summarized it as theft of credentials for an external file sharing platform. [Reported] ([Check Point Research, Threat Intelligence News 2026-07-27 (2026.07)](https://research.checkpoint.com/wp-content/uploads/2026/07/Threat_Intelligence_News_2026-07-27.pdf))
- Everest demanded CHF 10 million, and the company said it would not pay under any circumstances. [Official] ([BleepingComputer, Swiss rail giant Stadler rejects $12.3M ransom demand after cyberattack (2026.07)](https://bleepingcomputer.com/news/security/swiss-rail-giant-stadler-rejects-123m-ransom-demand-after-cyberattack))

## 3. Prevention Checkpoints

- **Shared platform accounts:** Apply MFA and IP restrictions even to file exchange platforms shared with vendors/partners, and periodically clean up vendor/partner accounts.
- **Retention limits:** Delete design and technical documents uploaded to shared platforms once the work is done, and review download logs.

## References

- The Record, Stadler refuses Everest ransom demand (2026.7.22): https://therecord.media/stadler-refuses-everest-ransom-demand
- BleepingComputer, Stadler rejects USD 12.3 million ransom (2026.7.22): https://bleepingcomputer.com/news/security/swiss-rail-giant-stadler-rejects-123m-ransom-demand-after-cyberattack
- Check Point Research, Threat Intelligence News (2026.7.27): https://research.checkpoint.com/wp-content/uploads/2026/07/Threat_Intelligence_News_2026-07-27.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
