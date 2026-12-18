# [Incident Record] Trellix (트렐릭스) (security vendor, US)

> Summary: Unauthorized access to part of a security vendor's source code repository. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0501-TRELLIX |
| Target | Trellix (security vendor, US) |
| Category | Overseas |
| Occurred | Undisclosed (no further activity after 4.18) |
| Disclosed | 5.1 |
| Type | Data leak |
| Damage | Unauthorized access to part of the source code repository |
| Cause | Access path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Security vendor Trellix disclosed on May 1 that there had been unauthorized access to part of its source code repository [Official]. RansomHouse claimed responsibility [Claimed].

## 2. Attack Techniques

- The company found unauthorized access in part of its source code repository, began incident response and notified law enforcement. [Official] ([Trellix, Important Update From Trellix (updated 2026.07.15)](https://www.trellix.com/statement/))
- It said there were no signs that the distribution/release process was altered or that the source code was exploited. [Official] ([Trellix, Important Update From Trellix (updated 2026.07.15)](https://www.trellix.com/statement/))
- It said there had been no successful unauthorized activity since April 18. [Official] ([Trellix, Important Update From Trellix (updated 2026.07.15)](https://www.trellix.com/statement/))
- RansomHouse claimed responsibility, but Trellix did not name the perpetrator. [Claimed] ([CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06)](https://cert.europa.eu/publications/threat-intelligence/cb26-06/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: Trellix official statement, CERT-EU May brief, Privacy Guides weekly roundup (citing BleepingComputer).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking source code repository access accounts and tokens and external collaborator permissions.
- **Build integrity:** Assuming a repository compromise, keep release signing and build artifact verification separate.

## References

- Trellix, Important Update From Trellix (updated 2026.07.15): https://www.trellix.com/statement/
- CERT-EU, Cyber Brief 26-06 - May 2026 (2026.06): https://cert.europa.eu/publications/threat-intelligence/cb26-06/
- Privacy Guides, Data Breach Roundup (May 1 - May 7, 2026) (2026.05.11): https://www.privacyguides.org/news/2026/05/11/data-breach-roundup-may-1-may-7-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
