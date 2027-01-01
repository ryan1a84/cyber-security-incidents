# [Incident Record] Digital Agency Government Solution Service (GSS) (Japan)

> Summary: Government shared work environment GSS breached via a VPN device vulnerability; about 246,000 records possibly leaked. About 2.5 months from detection to disclosure.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0911-JP-DIGITAL-AGENCY |
| Target | Digital Agency Government Solution Service (GSS) (Japan) |
| Category | Overseas |
| Occurred | 6.25 |
| Disclosed | 9.11 |
| Type | Data leak |
| Damage | Possible leak of names, emails, etc. in about 246,000 records of civil servants and related parties |
| Cause | Exploitation of a VPN device vulnerability; bulk access with a maintenance account |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- GSS is a shared work environment Japan's Digital Agency provides to multiple government agencies. Anomalous access was caught on June 25, exploitation of a VPN vulnerability was confirmed on July 9, and it was announced on September 11 [Official]. My Number, account and pension numbers were not included [Official].

## 2. Attack Techniques

- The intruder entered GSS through a vulnerability in an internet-connected VPN device. [Official] ([Digital Agency, On the possible leak of personal information of staff etc. due to unauthorized access to the Government Solution Service (2026.9)](https://www.digital.go.jp/news/2026-0911-01))
- On June 25, staff caught bulk file access using a maintenance vendor's account; on July 9, the account was suspended, external communication was blocked and the VPN was patched. [Official] ([Digital Agency, On the possible leak of personal information of staff etc. due to unauthorized access to the Government Solution Service (2026.9)](https://www.digital.go.jp/news/2026-0911-01))
- The vulnerability was a known medium-severity one, not a zero-day, and the product name was not disclosed. [Reported] ([Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9)](https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/))
- About 246,000 records may have leaked (about 189,000 civil servants etc. and about 57,000 business-related companies/individuals), consisting of names, emails, phone numbers and some addresses. [Official] ([Digital Agency, On the possible leak of personal information of staff etc. due to unauthorized access to the Government Solution Service (2026.9)](https://www.digital.go.jp/news/2026-0911-01))

## 3. Prevention Checkpoints

- **VPN devices:** Apply patches to externally exposed VPN devices within deadline even when severity is medium, and regularly check whether they have been applied.
- **Maintenance accounts:** Restrict vendor accounts' working hours and target servers, and catch bulk file access with real-time alerts.

## References

- Digital Agency, On the possible leak of personal information of staff etc. due to unauthorized access to the Government Solution Service (2026.9.11): https://www.digital.go.jp/news/2026-0911-01
- Privacy Guides, Data Breach Roundup (Sep 11 - 17, 2026) (2026.9.18): https://www.privacyguides.org/news/2026/09/18/data-breach-roundup-sep-11-17-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
