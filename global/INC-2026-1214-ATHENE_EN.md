# [Incident Record] Athene (annuities, Apollo group, USA)

> Summary: Personal data of a substantial number of people believed accessed (count undisclosed). Unauthorized system access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-ATHENE |
| Target | Athene (annuities, Apollo group, USA) |
| Category | Overseas |
| Occurred | 12.9 detected |
| Disclosed | 12.14 |
| Type | Data leak |
| Damage | Personal data of a substantial number of people believed accessed (count undisclosed) |
| Cause | Unauthorized system access, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Athene detected an intrusion on December 9 and disclosed it in an SEC filing on December 14. It believes personal information of a substantial number of people was accessed and is investigating. [Official]
- Some systems were taken offline but operations largely continued. No loss of company or customer funds was found. [Official]

## 2. Attack Techniques

- The company said its own AI tools helped detect the intrusion. [Reported] ([SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12)](https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/))
- After containment it added stronger verification for requests for information or system access. [Official] ([미국 증권거래위원회, Athene Holding Ltd. Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/1527469/000152746926000095/ahl-20261214.htm))
- The intrusion method and vulnerability type are undisclosed. [Official] ([미국 증권거래위원회, Athene Holding Ltd. Form 8-K (2026.12)](https://www.sec.gov/Archives/edgar/data/1527469/000152746926000095/ahl-20261214.htm))
- Where we looked: Athene filing, SecurityWeek.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Until the path is published, start by reviewing recent access to internet-facing systems and admin accounts.
- **Split policyholder data:** Store policyholder identifiers and account data separately and alert on bulk reads.

## References

- 미국 증권거래위원회, Athene Holding Ltd. Form 8-K (2026.12.14): https://www.sec.gov/Archives/edgar/data/1527469/000152746926000095/ahl-20261214.htm
- SecurityWeek, Cyberattack Wave Hits US Insurers as MetLife, Athene, Allstate Disclose Incidents (2026.12.16): https://www.securityweek.com/cyberattack-wave-hits-us-insurers-as-metlife-athene-allstate-come-forward/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
