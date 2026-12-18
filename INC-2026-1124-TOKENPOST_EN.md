# [Incident Record] TokenPost (토큰포스트) (crypto asset news outlet website)

> Summary: Members' contact details, wallet addresses, token transaction history, some session tokens. Admin account taken over, then a common script was tampered with to steal login information.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-TOKENPOST |
| Target | TokenPost (crypto asset news outlet website) |
| Category | Domestic |
| Occurred | 11.21 |
| Disclosed | 11.24 |
| Type | Admin account takeover |
| Damage | Members' contact details, wallet addresses, token transaction history, some session tokens |
| Cause | Admin account taken over, then a common script was tampered with to steal login information |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.21: An external attacker took over an admin account and queried member information, and tampered with the site's common script to send login tokens, session information and other data of members who logged in between 16:50 and 16:56 to an external destination. The company detected it the same day and invalidated that login information. [Reported]
- 11.24: Affected members were notified individually at their sign-up email. [Reported]
- 11.25: A leak notice and apology were posted on the website. Affected data comprises nicknames, emails, the last 4 digits of mobile phone numbers (full number for some), access IPs, crypto wallet addresses, some real names, and customer inquiry, point conversion and NEWS token transaction history; the total number of affected members was not disclosed. [Reported]

## 2. Attack Techniques

- The attacker took over an admin account and queried member information, but how the admin account was taken over and when the first intrusion occurred were not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Crypto asset news outlet TokenPost hacked… signs of leak of member information, wallet addresses and even token transaction history (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209769))
- The attacker tampered with the site's common script to send logged-in members' login tokens, session information, member ID numbers and access addresses to an external destination. [Reported] ([Dailysecu, [Exclusive] Crypto asset news outlet TokenPost hacked… signs of leak of member information, wallet addresses and even token transaction history (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209769))
- The company said it introduced mandatory two-factor authentication for admin logins and a limit on failed login attempts as follow-up measures. [Reported] ([Dailysecu, [Exclusive] Crypto asset news outlet TokenPost hacked… signs of leak of member information, wallet addresses and even token transaction history (2026.11.26)](https://www.dailysecu.com/news/articleView.html?idxno=209769))

## 3. Prevention Checkpoints

- **Admin accounts:** Apply multi-factor authentication and source IP restrictions to admin logins, and separate the privilege to modify common scripts from the admin console.
- **Detection:** Monitor hashes of common JS files and use CSP to block transfers to unauthorized external domains, so script tampering is caught immediately.
- **Reducing damage:** Handle session tokens only as HttpOnly cookies and add IP/device binding to block reuse of stolen tokens.

## References

- Dailysecu, [Exclusive] Crypto asset news outlet TokenPost hacked… signs of leak of member information, wallet addresses and even token transaction history (2026.11.26): https://www.dailysecu.com/news/articleView.html?idxno=209769

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
