# [Incident Record] ASOS (UK)

> Summary: Customer names and contact details accessed, fake app push notifications sent. Employee login details obtained by impersonation, used to access an external platform.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1006-ASOS |
| Target | ASOS (UK) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 10.6 |
| Type | Data leak |
| Damage | Customer names and contact details accessed, fake app push notifications sent |
| Cause | Employee account taken over by impersonating a trusted contact → access to external platform |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On October 6, an unauthorized push notification saying "the company has been hacked" was sent in ASOS's name to some customers' apps, and ASOS disclosed its investigation the same day [Official].
- It said basic personal data such as names and contact details was accessed and that card information and account passwords were not affected [Official]. The UK NCSC advised that customers who did not receive the notification should also consider themselves within the impact scope [Official].
- The number of affected customers was not disclosed.

## 2. Attack Techniques

- The attacker impersonated a trusted contact and obtained the login details of an employee account. [Official] ([ASOS, Latest ASOS Security Incident Update (2026.10)](https://www.asos.com/customer-care/engagement/unauthorised-asos-notification/))
- With this account the attacker accessed information on an external platform used by ASOS, and used the same access to send push notifications to customers. [Official] ([ASOS, Latest ASOS Security Incident Update (2026.10)](https://www.asos.com/customer-care/engagement/unauthorised-asos-notification/))
- The notification claimed control of a Snowflake instance, but Snowflake said it found no breach of its platform. [Reported] ([Infosecurity Magazine, ASOS Confirms Data Breach Linked to Stolen Employee Credentials (2026.10)](https://www.infosecurity-magazine.com/news/asos-data-breach-stolen-employee/))
- ASOS blocked access to the external customer communication platform, and experts saw the notification as an extortion attempt. [Reported] ([Intelligent CISO, ASOS confirms cyber-incident as customer information may have been accessed (2026.10.6)](https://www.intelligentciso.com/2026/10/06/asos-customers-urged-to-remain-vigilant-amid-apparent-cyber-incident/))

## 3. Prevention Checkpoints

- **Employee accounts:** Put phishing-resistant MFA and identity verification procedures in place so login details are not handed over to impersonation contacts.
- **External marketing and push platforms:** Minimize accounts with sending rights and add an approval step for sends to all customers.
- **Anomalous send detection:** Catch and stop bulk pushes with unusual wording or timing in real time.

## References

- ASOS, Latest ASOS Security Incident Update (2026.10): https://www.asos.com/customer-care/engagement/unauthorised-asos-notification/
- NCSC, Incident affecting ASOS customers (2026.10.6): https://www.ncsc.gov.uk/news/incident-affecting-asos-customers
- Intelligent CISO, ASOS confirms cyber-incident as customer information may have been accessed (2026.10.6): https://www.intelligentciso.com/2026/10/06/asos-customers-urged-to-remain-vigilant-amid-apparent-cyber-incident/
- Infosecurity Magazine, ASOS Confirms Data Breach Linked to Stolen Employee Credentials (2026.10): https://www.infosecurity-magazine.com/news/asos-data-breach-stolen-employee/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
