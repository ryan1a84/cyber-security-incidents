# [Incident Record] Fenris Creations (EVE Online, Iceland)

> Summary: Emails and character names of most accounts, some real names and dates of birth. Abuse of the login service's internal credentials exposed on a website.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1211-FENRIS-EVE-ONLINE |
| Target | Fenris Creations (EVE Online, Iceland) |
| Category | Overseas Game Company |
| Occurred | 12.5 |
| Disclosed | 12.11 |
| Type | Data leak |
| Damage | Emails and character names of most accounts, some real names and dates of birth |
| Cause | Abuse of the login service's internal credentials exposed on a website |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- EVE Online developer Fenris Creations (formerly CCP Games) announced on December 11 that player account information had been collected in bulk [Official].
- Passwords and payment information were not included, but the data can link characters to each other, characters to accounts and emails, and in some cases to real names [Official]. Because the company said 'most accounts', the impact scale was classified as Large.

## 2. Attack Techniques

- On December 5 (Saturday), a third party obtained internal credentials for the login service from one of the company's websites. [Official] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))
- Using these credentials, account information was collected in bulk. For most accounts, emails, account names and character names were taken; for some, mainly accounts created before June 2019, real names and dates of birth were also taken. [Official] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))
- It was detected on December 9; the same day the vulnerability was closed, the credentials were replaced, and related accounts and IPs were blocked. [Official] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))
- The company did not say in what form the credentials were exposed on the website, and said there were no signs of account takeover. [Official] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))
- It began the reporting process with the Icelandic Data Protection Authority and said EVE Vanguard accounts may also be within scope. [Official] ([EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12)](https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026))

## 3. Prevention Checkpoints

- **Credentials exposed on the web:** Run secret scanning before deployment so that no internal service credentials remain in website static files or configuration.
- **Login service API:** Even for internal credentials, limit the call volume and query scope of account lookup APIs and detect bulk queries.
- **Character-account links:** Store character, account and real-name link information separately, and set a retention period to delete real names and dates of birth of old accounts.

## References

- EVE Online, Important EVE Online Security Update – 11 December 2026 (2026.12.11): https://www.eveonline.com/news/view/important-eve-online-security-update-11-december-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 game table
