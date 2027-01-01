# [Incident Record] VT Cosmetic (브이티코스메틱) (ERP System)

> Summary: Customer order and shipping information; resident registration numbers and bank accounts of former employees and business partners. Unauthorized ERP access using stolen employee accounts.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1030-VT-COSMETIC |
| Target | VT Cosmetic (ERP System) |
| Category | Domestic |
| Occurred | 10.22 |
| Disclosed | 10.30 |
| Type | Account takeover (unauthorized ERP access) |
| Damage | Customer order and shipping information; resident registration numbers and bank accounts of former employees and business partners |
| Cause | Unauthorized ERP access using stolen employee accounts |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.22: On October 22–23, an external attacker accessed the ERP without authorization using stolen employee accounts and extracted personal information. [Reported]
- 10.27: The company became aware of the incident, blocked the attacker's access, changed passwords on all accounts, and strengthened second-factor authentication and access monitoring. [Reported]
- 10.30: In an apology on its website, it said customer names, phone numbers, shipping addresses and order information, as well as resident registration numbers and bank account numbers of former employees (including the former GMP (지엠피)) and sole-proprietor business partners, were leaked. It did not disclose the number of people affected and reported to the PIPC, KISA and investigative authorities. [Reported]

## 2. Attack Techniques

- An external attacker accessed the ERP using stolen employee accounts; how the accounts were stolen has not been confirmed. [Reported] ([Dailysecu (데일리시큐), VT Cosmetic hacked… personal information of customers, former employees and business partners leaked, including resident registration numbers and account information (2026.10.31)](https://www.dailysecu.com/news/articleView.html?idxno=209215))

## 3. Prevention Checkpoints

- **ERP access accounts:** Enforce two-step authentication on every account accessing the ERP from outside and restrict access IPs to the office network and VPN.
- **ERP access monitoring:** Set real-time alerts on off-hours and new-IP logins and on bulk lookups in the HR and business-partner modules.
- **Legacy data:** Purge resident registration numbers and bank account numbers of former employees and past business partners once the retention period ends, and encrypt them separately if they must be kept.

## References

- Dailysecu, VT Cosmetic hacked… personal information of customers, former employees and business partners leaked, including resident registration numbers and account information (2026.10.31): https://www.dailysecu.com/news/articleView.html?idxno=209215

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
