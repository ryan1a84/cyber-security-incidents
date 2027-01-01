# [Incident Record] Tokyo Shoko Research (company data search service, Japan)

> Summary: Data on up to ~4.34 million companies viewed, incl. representatives' names. Bulk searches through service accounts, how obtained is under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-TOKYO-SHOKO-RESEARCH |
| Target | Tokyo Shoko Research (company data search service, Japan) |
| Category | Overseas |
| Occurred | 12.10-12.13 |
| Disclosed | 12.21 |
| Type | Unauthorized access |
| Damage | Data on up to ~4.34 million companies viewed, incl. representatives' names |
| Cause | Bulk searches through service accounts, how obtained is under investigation |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- From December 10 to 13 a third party gained unauthorized access to some functions of the company search service and searched and viewed company records. [Official]
- It covers names, industries, company codes, head office districts and representatives' names of up to about 4.34 million companies. Only the representatives' names count as personal data. [Official]
- The company suspended the accounts used and says it has seen no further access. [Official]

## 2. Attack Techniques

- The attacker appears to have collected company data by repeating searches in bulk with service accounts. [Inferred] ([Tokyo Shoko Research, notice on unauthorized access to company search service (2026.12)](https://www.tsr-net.co.jp/release/detail/1203671_1522.html))
- The intrusion method and vulnerability type are undisclosed. [Official] ([Tokyo Shoko Research, notice on unauthorized access to company search service (2026.12)](https://www.tsr-net.co.jp/release/detail/1203671_1522.html))
- Where we looked: Tokyo Shoko Research notice.

## 3. Prevention Checkpoints

- **Bulk search limits:** Cap daily lookups per account and suspend automatically when volume is abnormal.
- **Account protection:** Apply MFA and IP limits to paid data service accounts. (based on inferred path)

## References

- Tokyo Shoko Research, notice on unauthorized access to company search service (2026.12.21): https://www.tsr-net.co.jp/release/detail/1203671_1522.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
