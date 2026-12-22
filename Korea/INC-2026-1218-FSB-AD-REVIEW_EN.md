# [Incident Record] Korea Federation of Savings Banks (저축은행중앙회) (ad review system)

> Summary: 8 data items of member banks' employees; scale undisclosed. Unauthorized login with a stolen member account; system maintained by an outsourced vendor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-FSB-AD-REVIEW |
| Target | Korea Federation of Savings Banks (ad review system) |
| Category | Domestic |
| Occurred | 11.28 |
| Disclosed | 12.18 |
| Type | Login with stolen account |
| Damage | 8 data items of member banks' employees; scale undisclosed |
| Cause | Unauthorized login with a stolen member account; system maintained by an outsourced vendor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- 11.28: An external attacker logged in to the ad review system without authorization. [Reported]
- 12.18: The federation notified member banks of the leak. The 8 items are savings bank name, name, department, title, ID, email, office phone and mobile phone; passwords were not included. The overall scale was not disclosed. [Reported]
- 12.18: It blocked the suspicious account and access from overseas IPs, and reported to the financial authorities and KISA. [Reported]

## 2. Attack Techniques

- The attacker appears to have taken over a member account and logged in with it. How the account was first stolen was not disclosed. [Reported] ([Dailysecu, Korea Federation of Savings Banks ad review system hacked… member banks' employee data leaked (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210356))
- The system is reportedly maintained by an outsourced vendor. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210356))
- Since access from overseas IPs was blocked afterwards, logins to member accounts from abroad appear to have been possible. [Inferred]

## 3. Prevention Checkpoints

- **Member account logins:** Put second-factor authentication on member bank accounts and block overseas IP logins by default.
- **Monitoring an outsourced system:** Even when a vendor runs it, have the federation receive login logs directly and alert on new devices and new IPs.
- **Secondary damage:** Affiliation, title and contact details leaked together, so warn member bank employees about impersonation and spear phishing.

## References

- Dailysecu (데일리시큐), Korea Federation of Savings Banks ad review system hacked… member banks' employee data leaked (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210356

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
