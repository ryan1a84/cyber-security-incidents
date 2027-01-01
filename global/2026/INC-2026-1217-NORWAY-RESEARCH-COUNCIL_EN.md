# [Incident Record] Research Council of Norway (via OutSystems backups)

> Summary: Data from about 5% of grant and tax-credit applications. Backup files left at a former cloud vendor were stolen.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-NORWAY-RESEARCH-COUNCIL |
| Target | Research Council of Norway (via OutSystems backups) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.17 |
| Type | Data leak |
| Damage | Data from about 5% of grant and tax-credit applications |
| Cause | Backup files left at a former cloud vendor were stolen |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- OutSystems, a cloud supplier formerly used by the Research Council of Norway, was breached and application data were stolen. [Official]
- About 5% of applications and projects are affected: seven years of Skattefunn tax-credit applications and others created from April to September 2026. Attachments are not included. [Official]
- The Council's own systems were not breached. Those affected were emailed by Dec 16 and police are investigating. [Official]

## 2. Attack Techniques

- The Council left the cloud service in September 2026, but the supplier kept backup files that should have been deleted, and those were stolen. [Official] ([Research Council of Norway, Updates on the data breach (2026.12)](https://www.forskningsradet.no/en/news/2026/update-data-breach/))
- The Council did not know the supplier still held the backups. [Official] ([Research Council of Norway, Updates on the data breach (2026.12)](https://www.forskningsradet.no/en/news/2026/update-data-breach/))
- Where we looked: Research Council of Norway notice.

## 3. Prevention Checkpoints

- **Verify deletion after migration:** When leaving a cloud service, get proof that backups are deleted too and verify it yourself.
- **Hold the backup keys:** Encrypt vendor-held backups with your own keys so destroying the key at contract end makes them unreadable.
- **Minimize vendor data:** Send vendors only the customer fields the job needs, and get proof of deletion once it is done.

## References

- Research Council of Norway, Updates on the data breach (2026.12.18): https://www.forskningsradet.no/en/news/2026/update-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
