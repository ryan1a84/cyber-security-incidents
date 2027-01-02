# [Incident Record] Zapier (automation platform, internal analytics tool Looker, USA)

> Summary: Customer names, emails, password hashes; API keys typed into automations possibly exposed; scale undisclosed. Internal analytics tool queried with an employee account.

| Field | Value |
|---|---|
| Incident ID | INC-2027-0101-ZAPIER |
| Target | Zapier (automation platform, internal analytics tool Looker, USA) |
| Category | Overseas |
| Occurred | 2026.3.30–2026.7.27 |
| Disclosed | 1.1 |
| Type | Account takeover |
| Damage | Customer names, emails, password hashes; API keys typed into automations possibly exposed; scale undisclosed |
| Cause | Internal analytics tool queried with an employee account |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 2026.3.30–7.27: An outsider entered the internal analytics tool with an employee account and queried customer records. [Official]
- 2026.12.31 14:15 Pacific: A bulletin was published. That is 2027.1.1 in Korea. [Official]
- Zapier says to treat keys and tokens typed into automation steps as exposed, including paused and deleted ones. [Official]
- The number of customers is undisclosed. The scale is set to Large because the platform links many companies' systems. [Inferred]

## 2. Attack Techniques

- The attacker used the account's existing rights to query data in Looker. How the account was obtained is undisclosed. [Official] ([Zapier, Security Bulletin: Unauthorized access to internal analytics tool (2026.12.31)](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool))
- The company revoked sessions and enforced SSO and MFA on the tool without exceptions. [Official] ([Zapier, Security Bulletin: Unauthorized access to internal analytics tool (2026.12.31)](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool))
- Where we looked: the Zapier bulletin, The Hacker News.

## 3. Prevention Checkpoints

- **Zapier users:** Rotate every key and token typed into steps and move them to app connections.
- **Analytics tools:** Put MFA and bulk-query alerts on BI tools that hold customer data.

## References

- Zapier, Security Bulletin: Unauthorized access to internal analytics tool (2026.12.31): https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool
- The Hacker News, Zapier Breach Exposes Customer Records (2027.1.1): https://thehackernews.com/2027/01/zapier-breach-exposes-customer-records.html

---
Source: Security Incident Records, 2027
