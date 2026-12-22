# [Incident Record] Gowid (고위드) (spend optimization GWS subscription billing)

> Summary: Repeated abnormal charges to 656 client companies (fully cancelled). A shared internal admin account was compromised and used to run the recurring payment approval function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1028-GOWID |
| Target | Gowid (spend optimization GWS subscription billing) |
| Category | Domestic |
| Occurred | 10.27 |
| Disclosed | 10.28 |
| Type | Admin account takeover |
| Damage | Repeated abnormal charges to 656 client companies (fully cancelled) |
| Cause | A shared internal admin account was compromised and used to run the recurring payment approval function |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.27: An outsider gained unauthorized access to the GWS subscription billing and payment function of the spend optimization service, and abnormal charges occurred repeatedly. [Official]
- 10.27: The company said all charges were cancelled at the PG level within 1 hour 47 minutes of the incident, so there was no actual financial loss. [Official]
- 10.28: The customer data leak, abnormal charges and the incident report were first reported. The company reported to KISA and the PIPC within 24 hours. [Reported]
- 11.10: The company said 656 of the 770 companies using GWS received payment approval text messages and 7 cancelled their contracts. It explained that full card numbers were not stored internally, so they were not leaked. [Reported]

## 2. Attack Techniques

- An internal admin account with access to the recurring payment approval function was compromised, and the attacker used it to run the approval function and trigger recurring payments repeatedly. [Reported] ([Byline Network (바이라인네트워크), Gowid subscription billing system breached… 656 companies affected, actual loss KRW 0 (2026.11.10)](https://byline.network/2026/11/1110-5/))
- Before the incident several staff members shared one admin account; afterwards it was split into one account per person with access and activity logs kept. [Reported] ([Byline Network, Gowid subscription billing system breached… 656 companies affected, actual loss KRW 0 (2026.11.10)](https://byline.network/2026/11/1110-5/))
- How the admin account was taken over has not been disclosed. [Reported] ([Byline Network, Gowid subscription billing system breached… 656 companies affected, actual loss KRW 0 (2026.11.10)](https://byline.network/2026/11/1110-5/))

## 3. Prevention Checkpoints

- **Payment approval admin accounts:** Eliminate shared accounts and apply multi-factor authentication and access IP restrictions to per-person accounts.
- **Recurring payment execution:** Put limits and real-time alerts on repeated approvals and bulk execution in a short time so they are stopped immediately.
- **Client data:** Separate permissions for the payment function and for viewing client contact information so that one account cannot reach both.

## References

- Byline Network, Gowid subscription billing system breached… 656 companies affected, actual loss KRW 0 (2026.11.10): https://byline.network/2026/11/1110-5/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
