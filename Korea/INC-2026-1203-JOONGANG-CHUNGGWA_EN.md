# [Incident Record] Joongang Chunggwa (중앙청과) (business system and website members)

> Summary: Names and IDs (some with mobile phone numbers) in 4,187 and 183 member records. An external attacker used an account to access the business system (account source undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-JOONGANG-CHUNGGWA |
| Target | Joongang Chunggwa (business system and website members) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.3 |
| Type | Unauthorized access |
| Damage | Names and IDs (some with mobile phone numbers) in 4,187 and 183 member records |
| Cause | An external attacker used an account to access the business system (account source undisclosed) |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.1: The company confirmed a leak of website members' personal information due to unauthorized external access to its business system. [Reported]
- 12.3: An apology on the website announced the leak of 4,187 records of management number, name, ID and sign-up date, and 183 records that also included mobile phone numbers. Passwords were not included, and whether the records overlap was not disclosed. [Reported]
- 12.4: Isolation of the system network, deactivation of the account used in the attack and reports to the relevant authorities were reported. [Reported]

## 2. Attack Techniques

- An external attacker gained unauthorized access to the business system; the company revoked the privileges of the account used in the attack and deactivated it. How the account was taken over was not disclosed. [Reported] ([Dailysecu (데일리시큐), Garak Market's Joongang Chunggwa business system hacked… about 4,000 customer personal records leaked (2026.12.4)](https://www.dailysecu.com/news/articleView.html?idxno=209949))

## 3. Prevention Checkpoints

- **Business system accounts:** Apply MFA and access IP restrictions to business system accounts reachable from outside, and clean up unused accounts. (based on inferred path)
- **Access logs:** Set per-account threshold alerts on member DB queries and downloads to catch abnormal queries early.
- **Connected system check:** Confirm whether shipper and intermediate wholesaler data and trading/settlement systems were also reachable with the same account.

## References

- Dailysecu, Garak Market's Joongang Chunggwa business system hacked… about 4,000 customer personal records leaked (2026.12.4): https://www.dailysecu.com/news/articleView.html?idxno=209949

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
