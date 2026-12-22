# [Incident Record] Spigen Korea (슈피겐코리아) (overseas customer management Zendesk)

> Summary: Names and emails of up to 182 overseas customers and 264 employees. Unauthorized access to Zendesk; unconfirmed whether a Zendesk issue or account misuse.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1027-SPIGEN |
| Target | Spigen Korea (overseas customer management Zendesk) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.27 |
| Type | Unauthorized access to external customer management SaaS |
| Damage | Names and emails of up to 182 overseas customers and 264 employees |
| Cause | Unauthorized access to Zendesk; unconfirmed whether a Zendesk issue or account misuse |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.24: Around 2:30 p.m., signs of unauthorized access to the overseas customer management system (Zendesk) were confirmed. [Official]
- 10.27: A notice of the personal data leak was posted on the website, stating that names and emails of up to 182 overseas customers (estimated maximum) and 264 employees had been viewed. [Official]
- 10.28: It was reported that the company had blocked the access path, replaced all administrator credentials, strengthened two-step verification for administrators and begun real-time monitoring of audit logs. [Reported]

## 2. Attack Techniques

- An outsider gained unauthorized access to Zendesk, which manages data of customers who bought through overseas sales channels such as Amazon, and viewed the data. [Reported] ([Dailysecu (데일리시큐), Spigen Korea overseas customer management system hacked… data of up to 182 customers and 264 employees viewed (2026.10.28)](https://www.dailysecu.com/news/articleView.html?idxno=209136))
- It has not been confirmed whether the cause was a security issue on the Zendesk side or misuse of Spigen Korea accounts or permissions. [Reported] ([Dailysecu, Spigen Korea overseas customer management system hacked… data of up to 182 customers and 264 employees viewed (2026.10.28)](https://www.dailysecu.com/news/articleView.html?idxno=209136))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; web search (Spigen leak)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Enforce multi-factor authentication on Zendesk administrator and agent accounts, and clean up API tokens and integrated app permissions.
- **Cause undisclosed:** Feed SaaS audit logs into in-house monitoring to detect bulk lookups and exports.

## References

- Dailysecu, Spigen Korea overseas customer management system hacked… data of up to 182 customers and 264 employees viewed (2026.10.28): https://www.dailysecu.com/news/articleView.html?idxno=209136

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
