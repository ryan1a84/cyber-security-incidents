# [Incident Record] OpsNow (옵스나우) (cloud cost management platform)

> Summary: Customers' names, emails and company names, cloud integration information. An external attacker accessed the system by posing with admin privileges.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-OPSNOW |
| Target | OpsNow (cloud cost management platform) |
| Category | Domestic |
| Occurred | 11.25 |
| Disclosed | 12.2 |
| Type | Misuse of admin privileges |
| Damage | Customers' names, emails and company names, cloud integration information |
| Cause | An external attacker accessed the system by posing with admin privileges |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.25: An external attacker accessed the company's systems by posing with admin privileges, and the company confirmed signs of anomalies the same day. [Reported]
- 11.26: It reported to the Korea Internet & Security Agency (KISA). [Reported]
- 12.2: It was reported that customers' names, emails and company names and some information needed for customers' AWS, Azure and GCP integrations were leaked. The number of affected customers and the type of integration information were not disclosed. [Reported]

## 2. Attack Techniques

- An external attacker accessed the system by posing with admin privileges. [Reported] ([Dailysecu (데일리시큐), Cloud management company OpsNow hacked… customer information and AWS, Azure and GCP integration information leaked (2026.12.2)](https://www.dailysecu.com/news/articleView.html?idxno=209911))
- As a response, the company cleaned up the compromised admin accounts and privileges and blocked the attack IPs. [Reported] ([Dailysecu, Cloud management company OpsNow hacked… customer information and AWS, Azure and GCP integration information leaked (2026.12.2)](https://www.dailysecu.com/news/articleView.html?idxno=209911))

## 3. Prevention Checkpoints

- **Admin accounts:** Apply MFA and source IP restrictions to admin functions, and check server-side validation of privilege escalation and proxy login functions. (based on inferred path)
- **Cloud integration information:** Store customer integration keys separately in a vault and log an alert when they are viewed; revoke and reissue potentially leaked keys together with customers.
- **Customer checks:** Guide customers to check the CloudTrail and activity logs of integrated cloud accounts for abnormal API calls after the incident.

## References

- Dailysecu, Cloud management company OpsNow hacked… customer information and AWS, Azure and GCP integration information leaked (2026.12.2): https://www.dailysecu.com/news/articleView.html?idxno=209911

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
