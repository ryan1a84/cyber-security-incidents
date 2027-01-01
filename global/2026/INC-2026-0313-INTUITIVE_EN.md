# [Incident Record] Intuitive Surgical (da Vinci surgical robot, United States)

> Summary: Surgical robot maker's employee fell for targeted phishing; customer and employee data in internal business apps leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0313-INTUITIVE |
| Target | Intuitive Surgical (da Vinci surgical robot, United States) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.13 |
| Type | Data leak |
| Damage | Customer business contact info, employee and company data leaked |
| Cause | Access to internal business network via targeted phishing of employees |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Intuitive Surgical disclosed a targeted phishing incident on March 13 (Fri) [Official].
- It said da Vinci and Ion surgical robots and digital products, the production network, and hospital customer networks were not affected [Official].

## 2. Attack Techniques

- The company said an employee's access was taken over through "targeted phishing", allowing an outsider into the internal business management network. [Official] ([Intuitive, Intuitive statement on recent cybersecurity incident (2026.3, updated June)](https://www.intuitive.com/en-us/about-us/newsroom/Intuitive-statement-on-cybersecurity-incident))
- Customer business and contact info and employee and company data were accessed in some internal business applications. [Official] ([Intuitive, Intuitive statement on recent cybersecurity incident (2026.3, updated June)](https://www.intuitive.com/en-us/about-us/newsroom/Intuitive-statement-on-cybersecurity-incident))
- A June update said the investigation was complete and there were no signs of access to other business apps or misuse of the information. [Official] ([Intuitive, Intuitive statement on recent cybersecurity incident (2026.3, updated June)](https://www.intuitive.com/en-us/about-us/newsroom/Intuitive-statement-on-cybersecurity-incident))
- The attack period and number of people affected were not disclosed. [Reported] ([SecurityWeek, Robotic Surgery Giant Intuitive Discloses Cyberattack (2026.3)](https://www.securityweek.com/robotic-surgery-giant-intuitive-discloses-cyberattack/))

## 3. Prevention Checkpoints

- **Employee phishing:** Apply phishing-resistant MFA to business app SSO, and shorten session lifetimes to prevent reuse of stolen sessions.
- **Business network separation:** Maintain the separation between the business management network and product/production networks, and monitor boundary access.
- **Bulk lookups:** Raise alerts on bulk lookups and exports of customer data in business apps.

## References

- Intuitive, Intuitive statement on recent cybersecurity incident (2026.3, updated June): https://www.intuitive.com/en-us/about-us/newsroom/Intuitive-statement-on-cybersecurity-incident
- SecurityWeek, Robotic Surgery Giant Intuitive Discloses Cyberattack (2026.3.17): https://www.securityweek.com/robotic-surgery-giant-intuitive-discloses-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
