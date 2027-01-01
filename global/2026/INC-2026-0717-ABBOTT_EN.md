# [Incident Record] Abbott (USA)

> Summary: Data of about 14.5 million patients on legacy cancer diagnostics systems. Claimed theft of SSO accounts through voice phishing targeting employees.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0717-ABBOTT |
| Target | Abbott (USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.17 |
| Type | Data leak |
| Damage | Data of about 14.5 million patients on legacy cancer diagnostics systems |
| Cause | Claimed theft of SSO accounts through voice phishing targeting employees |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Abbott confirmed unauthorized access to some internal systems of its cancer diagnostics division (former Exact Sciences systems) [Official].
- ShinyHunters claimed it voice-phished several employees in mid-June, stole Microsoft Entra SSO accounts, and exfiltrated 30 million rows of customer data and more than 1 million SSNs [Claimed].
- Separately, ShadowByt3$ claimed to have breached LabCentral, an externally hosted customer portal, but Abbott countered that it holds only public reference documents [Official].
- Follow-up (12.22): Abbott began notifying patients in December; about 14.5 million people are counted, tied to legacy systems of its former Exact Sciences cancer diagnostics business [Reported].

## 2. Attack Techniques

- The company said there was unauthorized access to limited internal systems of the cancer diagnostics division and that it did not spread to other divisions. [Official] ([BleepingComputer, Abbott Laboratories probes two cyber incidents amid extortion claims (2026.07)](https://www.bleepingcomputer.com/news/security/abbott-laboratories-probes-two-cyber-incidents-amid-extortion-claims/))
- ShinyHunters claimed it stole Entra SSO accounts through voice phishing targeting employees in mid-June and took data from ServiceNow, SharePoint, Databricks and Coupa. [Claimed] ([BleepingComputer, Abbott Laboratories probes two cyber incidents amid extortion claims (2026.07)](https://www.bleepingcomputer.com/news/security/abbott-laboratories-probes-two-cyber-incidents-amid-extortion-claims/))
- ShadowByt3$ claimed that on July 4 it entered the LabCentral portal using stolen customer credentials and slowly exfiltrated files via API. [Claimed] ([BleepingComputer, Abbott Laboratories probes two cyber incidents amid extortion claims (2026.07)](https://www.bleepingcomputer.com/news/security/abbott-laboratories-probes-two-cyber-incidents-amid-extortion-claims/))
- Security Boulevard summarized it as a double-extortion incident by two groups. [Reported] ([Security Boulevard, The July 2026 data breach roundup (2026.08)](https://securityboulevard.com/2026/08/from-perimeter-disruption-to-double-extortion-the-july-2026-data-breach-roundup/))

## 3. Prevention Checkpoints

- **SSO accounts:** Strengthen identity verification when the help desk re-enrolls MFA or resets passwords over the phone (based on inferred path).
- **SaaS chaining:** Detect bulk queries and exports across SaaS apps opened by a single SSO together (based on inferred path).

## References

- BleepingComputer, Abbott investigates two cyber incidents (2026.7.17): https://www.bleepingcomputer.com/news/security/abbott-laboratories-probes-two-cyber-incidents-amid-extortion-claims/
- Security Boulevard, July 2026 data breach roundup (2026.8): https://securityboulevard.com/2026/08/from-perimeter-disruption-to-double-extortion-the-july-2026-data-breach-roundup/
- HIPAA Journal, Abbott Notifies 14.5 Million Individuals About July 2026 Data Breach (2026.12.22): https://www.hipaajournal.com/abbott-investigating-cyberattack-claims/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
