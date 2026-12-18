# [Incident Record] ServiceNow customer instances (unauthenticated API, USA)

> Summary: Customer instance tables queried via an unauthenticated API. Disclosed after a quiet patch on 6.5; number of affected customers undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0609-SERVICENOW-API |
| Target | ServiceNow customer instances (unauthenticated API, USA) |
| Category | Overseas |
| Occurred |  |
| Disclosed | 6.9 |
| Type | Data leak |
| Damage | Customer instance tables queried; number of customers undisclosed |
| Cause | Missing authentication on an API endpoint (unauthenticated access) |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- One ServiceNow API endpoint was open without authentication, and customer instance tables were queried from outside [Official].
- ServiceNow applied a security update to hosted instances on June 5 and then notified customers through a support notice and individual cases [Official].
- On June 10 it corrected itself, saying the observed activity was more likely bug bounty–related researcher activity than a malicious attacker [Official].

## 2. Attack Techniques

- The notice described it as an issue where "unauthenticated users could, under certain conditions, gain broader instance access than intended". [Official] ([BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6)](https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/))
- The fix changed the configuration so that the API endpoint can be used only by authenticated users. Affected were Australia release customers and customers on earlier releases who had changed a specific setting. [Official] ([BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6)](https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/))
- Administrators claimed that the `/api/now/related_list_edit/create` endpoint had `requires_authentication=false`, but this has not been confirmed. [Claimed] ([BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6)](https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/))
- A similar issue came in through the bug bounty on April 22, and activity targeting customer instances began a few days before the June 5 patch. [Official] ([BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6)](https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/))

## 3. Prevention Checkpoints

- **API authentication settings:** For each new release, list whether each endpoint requires authentication and review unauthenticated endpoints separately.
- **Bug bounty intake:** It took six weeks from report intake (4.22) to patch (6.5). Set an emergency handling standard for reports of unauthenticated data access.
- **Customer-side detection:** SaaS customers should also look in instance API logs for unauthenticated requests and bulk table queries from unfamiliar IPs.

## References

- BleepingComputer, ServiceNow discloses security incident exposing customer data (2026.6.9): https://www.bleepingcomputer.com/news/security/servicenow-discloses-security-incident-exposing-customer-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
