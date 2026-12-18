# [Incident Record] Mirae Asset Global Investments (미래에셋자산운용) (business web system)

> Summary: Business system data leaked, scope under investigation. Business web system vulnerability exploited; externally created accounts present.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1028-MIRAE-ASSET-AM |
| Target | Mirae Asset Global Investments (business web system) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.28 |
| Type | Web vulnerability |
| Damage | Business system data leaked, scope under investigation |
| Cause | Business web system vulnerability exploited; externally created accounts present |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.28: It said it had identified and blocked signs of abnormal access from external IPs on some business web systems. [Official]
- 10.28: It said there was a data leak, but no leak of unique identification information or personal credit information, and no traces of direct server/DB intrusion. The scope of impact is under investigation. [Official]
- 10.28: It was reported that it had reported the breach to the Financial Services Commission and the Financial Supervisory Service (FSS). [Reported]

## 2. Attack Techniques

- The company said it identified abnormal access from external IPs and completed security measures for the vulnerability concerned. [Reported] ([Asia Economy (아시아경제), Mirae Asset Global Investments hacking incident… "No sensitive data leaked" (2026.10.28)](https://core.asiae.co.kr/article/2026102810195139692))
- It applied emergency web application firewall (WAF) measures and deactivated externally created accounts. [Reported] ([Asia Economy, Mirae Asset Global Investments hacking incident… "No sensitive data leaked" (2026.10.28)](https://core.asiae.co.kr/article/2026102810195139692))

## 3. Prevention Checkpoints

- **Business web system:** Block external use of sign-up/account creation functions and require approval for account creation. (based on inferred path)
- **Detection:** Make new account creation and bulk queries real-time alert targets, and review WAF logs continuously.
- **Damage reduction:** Limit the personal data the business web system can query to what the work requires.

## References

- Asia Economy, Mirae Asset Global Investments hacking incident… "No sensitive data leaked" (2026.10.28): https://core.asiae.co.kr/article/2026102810195139692

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
