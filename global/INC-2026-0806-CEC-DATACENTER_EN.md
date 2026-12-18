# [Incident Record] CEC (シーイーシー) (IT services / data center, Japan)

> Summary: IT services company CEC's Tokyo Second Data Center suffered an outage due to unauthorized access. Reported as a ransomware attack.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0806-CEC-DATACENTER |
| Target | CEC (シーイーシー) (IT services / data center, Japan) |
| Category | Overseas |
| Occurred | 8.5 |
| Disclosed | 8.6 |
| Type | Service outage |
| Damage | Service outage at Tokyo Second Data Center |
| Cause | Outage due to unauthorized access; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japanese IT services company CEC announced a data center service outage on August 6 and issued a follow-up report on the 7th [Official].
- ScanNetSecurity covered it as a ransomware attack [Reported]. Services of client companies using the data center also appear to have been affected, but the scope was not disclosed [Inferred].

## 2. Attack Techniques

- Around 11 a.m. on August 5, an outage due to unauthorized access occurred at the Tokyo Second Data Center. [Official] ([ScanNetSecurity, Ransomware attack on CEC data center (2026.8)](https://scan.netsecurity.ne.jp/article/2026/08/20/55973.html))
- Comparitech counted CEC as a technology-sector ransomware victim confirmed in August. [Reported] ([Comparitech, August 2026 ransomware roundup (2026.8)](https://www.comparitech.com/news/ransomware-roundup-august-2026/))
- Whether information leaked and the scope of damage per client company were not confirmed as of the articles. [Reported] ([ScanNetSecurity, Ransomware attack on CEC data center (2026.8)](https://scan.netsecurity.ne.jp/article/2026/08/20/55973.html))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity August ransomware list, Comparitech August roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Separate customer networks and management networks in data center operations, and review authentication on remote management paths.
- **Reducing damage:** Define per-client recovery order and alternate operating procedures at the contract stage.

## References

- ScanNetSecurity, Ransomware attack on CEC's data center causes outage (2026.8.20): https://scan.netsecurity.ne.jp/article/2026/08/20/55973.html
- Comparitech, Ransomware roundup: August 2026 (2026.8 tally): https://www.comparitech.com/news/ransomware-roundup-august-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
