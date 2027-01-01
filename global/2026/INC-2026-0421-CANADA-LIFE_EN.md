# [Incident Record] Canada Life (insurance, Canada)

> Summary: Unauthorized access to some applications via an employee account, some customer information leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0421-CANADA-LIFE |
| Target | Canada Life (insurance, Canada) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.21 |
| Type | Data leak |
| Damage | Some customers' personal data leaked, scale undisclosed |
| Cause | Unauthorized access to some applications via an employee account |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Canadian insurer Canada Life announced that some customers' personal data was affected by unauthorized access through an employee account [Official]. ShinyHunters claimed 5.6 million Salesforce records, but the company only said 'some customers' [Claimed].

## 2. Attack Techniques

- It confirmed unauthorized access to certain applications via an employee account, and said operations are normal after blocking it. [Official] ([Canada Life, Canada Life recently identified a cyber incident (undated)](https://www.canadalife.com/about-us/news-highlights/news/canada-life-recently-identified-a-cyber-incident.html))
- It is investigating with external experts, has reported to authorities, and is providing credit monitoring to affected customers. [Official] ([Canada Life, Canada Life recently identified a cyber incident (undated)](https://www.canadalife.com/about-us/news-highlights/news/canada-life-recently-identified-a-cyber-incident.html))
- ShinyHunters claimed to have taken about 5.6 million Salesforce records. [Claimed] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))

## 3. Prevention Checkpoints

- **Employee accounts:** Apply phishing-resistant MFA to SaaS and business app logins, and strengthen helpdesk account recovery procedures.
- **Anomaly detection:** Detect bulk queries and exports by a single account and terminate the session immediately.

## References

- Canada Life, Canada Life recently identified a cyber incident (undated): https://www.canadalife.com/about-us/news-highlights/news/canada-life-recently-identified-a-cyber-incident.html
- BlackFog, The State of Ransomware: April 2026 (2026.4 roundup): https://blackfog.com/the-state-of-ransomware-april-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
