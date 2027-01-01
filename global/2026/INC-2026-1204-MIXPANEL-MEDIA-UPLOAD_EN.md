# [Incident Record] Mixpanel (product analytics SaaS, USA)

> Summary: Unauthorized activity in some customer accounts; API keys reissued for all customers. Exploitation of a vulnerability in an open-source component used in the web app.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-MIXPANEL-MEDIA-UPLOAD |
| Target | Mixpanel (product analytics SaaS, USA) |
| Category | Overseas |
| Occurred | 11.26 |
| Disclosed | 12.4 |
| Type | Supply chain |
| Damage | Unauthorized activity in some customer accounts; API keys reissued for all customers |
| Cause | Exploitation of a vulnerability in an open-source component used in the web app |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Product analytics SaaS Mixpanel told customers that a web application vulnerability attack led to unauthorized activity in some customer accounts [Official].
- All customer and internal credentials were reset, breaking customer integrations; in Korea, Air Premia (에어프레미아) was affected (recorded separately in the domestic table).

## 2. Attack Techniques

- From November 26, the attacker targeted a media upload endpoint and exploited a vulnerability in third-party open-source software used in the web app. The name of the vulnerable component is undisclosed. [Official] ([SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12)](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/))
- It was detected on November 30 and the attack IPs were blocked; the vulnerability was fixed on December 1. Customers were notified by email from December 4. [Official] ([SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12)](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/))
- All users were logged out, customer and internal credentials reset, third-party OAuth access revoked and caches cleared; existing API secrets, OAuth tokens and service account credentials will not be restored. [Official] ([SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12)](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/))
- It said only some customers were affected but did not disclose whether customer data was leaked or how many customers. [Reported] ([SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12)](https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/))

## 3. Prevention Checkpoints

- **Upload endpoints:** Manage open-source libraries used for file upload handling via SBOM and apply security patches quickly.
- **Integration keys:** Rotate API secrets and service account keys for analytics SaaS regularly, and prepare a rotation procedure in advance so integrations don't stop when keys change.
- **Data passed on:** Remove or pseudonymize personal data fields in events sent to analytics SaaS.

## References

- SecurityWeek, Mixpanel Resets Credentials in Response to Cyberattack (2026.12.7): https://www.securityweek.com/mixpanel-resets-credentials-in-response-to-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
