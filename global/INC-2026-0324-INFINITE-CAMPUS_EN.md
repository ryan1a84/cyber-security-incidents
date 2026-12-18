# [Incident Record] Infinite Campus (Student Information SaaS, USA)

> Summary: A student information vendor employee's Salesforce account was breached, leaking school staff contact details; ShinyHunters made extortion threats.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0324-INFINITE-CAMPUS |
| Target | Infinite Campus (Student Information SaaS, USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.24 |
| Type | Data leak |
| Damage | Employee Salesforce account compromised; school staff contact details leaked |
| Cause | Employee Salesforce account takeover (ShinyHunters extortion) |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Infinite Campus, a student information SaaS used by some 3,200 US schools, notified customers of a breach on March 24 [Official].
- ShinyHunters had posted a "final warning" on its leak site the day before and set a negotiation deadline of March 25 [Claimed].

## 2. Attack Techniques

- The company said a hacker accessed one employee's Salesforce account and did not say how the account was breached. [Official] ([BleepingComputer, Infinite Campus warns of breach after ShinyHunters claims data theft (2026.3)](https://www.bleepingcomputer.com/news/security/infinite-campus-warns-of-breach-after-shinyhunters-claims-data-theft/))
- It said the leaked information was mostly staff names and contact details already public on school websites and that there was no access to the customer DB. [Official] ([BleepingComputer, Infinite Campus warns of breach after ShinyHunters claims data theft (2026.3)](https://www.bleepingcomputer.com/news/security/infinite-campus-warns-of-breach-after-shinyhunters-claims-data-theft/))
- The company blocked some customer-facing services for users without IP restrictions and said it would not negotiate. [Official] ([BleepingComputer, Infinite Campus warns of breach after ShinyHunters claims data theft (2026.3)](https://www.bleepingcomputer.com/news/security/infinite-campus-warns-of-breach-after-shinyhunters-claims-data-theft/))

## 3. Prevention Checkpoints

- **CRM accounts:** Apply phishing-resistant MFA and access IP restrictions to CRMs such as Salesforce.
- **Bulk exports:** Raise alerts on bulk CRM report and API queries.

## References

- BleepingComputer, Infinite Campus warns of breach after ShinyHunters claims data theft (2026.3.24): https://www.bleepingcomputer.com/news/security/infinite-campus-warns-of-breach-after-shinyhunters-claims-data-theft/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
