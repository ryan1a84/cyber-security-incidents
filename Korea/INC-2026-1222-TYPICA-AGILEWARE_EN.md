# [Incident Record] TYPICA (티피카) (green coffee trading platform, via former vendor Agileware)

> Summary: 2,101 customer records: store, name, contacts, address, tax IDs; Korean share undisclosed. Customer data left at a vendor after the contract ended.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-TYPICA-AGILEWARE |
| Target | TYPICA (티피카) (green coffee trading platform, via former vendor Agileware) |
| Category | Domestic |
| Occurred | 11.14 |
| Disclosed | 12.22 |
| Type | Supply chain (vendor) |
| Damage | 2,101 customer records: store, name, contacts, address, tax IDs; Korean share undisclosed |
| Cause | Customer data left at a vendor after the contract ended |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 11.14: Agileware, the Japanese IT firm that ran the old platform, was hacked. [Reported]
- TYPICA was told on 12.3, confirmed its data on 12.21, and posted a Korean notice on 12.22. [Reported]
- It covers customers of the old platform from 2021.3 to 2023.9. No passwords or card data. [Reported]
- TYPICA asked for deletion when the contract ended in July, but some data remained. [Reported]

## 2. Attack Techniques

- Attackers used a flaw in an exposed test server to steal internal credentials, then reached the storage area. [Reported] ([Daily Secu, 2,101 TYPICA customer records leaked (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210539))
- Where we looked: Daily Secu (citing TYPICA and Agileware notices).

## 3. Prevention Checkpoints

- **Contract end:** Do not stop at a deletion request; get proof that backups were erased too.
- **Test servers:** Take them off the internet and keep no production keys on them.

## References

- Daily Secu, 2,101 TYPICA customer records leaked (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210539

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
