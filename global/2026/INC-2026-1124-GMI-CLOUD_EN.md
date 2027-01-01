# [Incident Record] GMI Cloud (AI inference service, US)

> Summary: Prompts and responses sent 10.18–11.18 may be exposed; count undisclosed. Compromised credentials used to reach a logging and monitoring system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-GMI-CLOUD |
| Target | GMI Cloud (AI inference service, US) |
| Category | Overseas |
| Occurred | 10.21 |
| Disclosed | 11.24 |
| Type | Data leak |
| Damage | Prompts and responses sent 10.18–11.18 may be exposed; count undisclosed |
| Cause | Compromised credentials used to reach a logging and monitoring system |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 10.21–10.22 and again from 10.27: an outsider entered the logging and monitoring system behind the inference service. No access was seen after 11.17. [Official]
- The system kept about three days of request content. The company treats all requests from 10.18 to 11.18 as exposed, incl. those sent through OpenRouter. [Official]
- The system was taken offline on 10.22, but the second set of credentials was revoked only on 11.18. Disclosed on 11.24. [Official]

## 2. Attack Techniques

- Two compromised credentials were used, and a later separate route also used compromised credentials. How they leaked is undisclosed. [Official] ([GMI Cloud, Security incident affecting GMI Cloud endpoints on OpenRouter (2026.11.24)](https://www.gmicloud.ai/en/blog/security-incident-affecting-gmi-cloud-endpoints-on-openrouter))
- Test keys that a security researcher placed in prompts were later used without permission. [Official] ([GMI Cloud, Security incident affecting GMI Cloud endpoints on OpenRouter (2026.11.24)](https://www.gmicloud.ai/en/blog/security-incident-affecting-gmi-cloud-endpoints-on-openrouter))
- Where we looked: GMI Cloud notice.

## 3. Prevention Checkpoints

- **Prompt logs:** Do not keep request bodies in inference logs, or mask secrets if you must.
- **Customers:** Reissue API keys and tokens that were put in prompts during this period.

## References

- GMI Cloud, Security incident affecting GMI Cloud endpoints on OpenRouter (2026.11.24): https://www.gmicloud.ai/en/blog/security-incident-affecting-gmi-cloud-endpoints-on-openrouter

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
