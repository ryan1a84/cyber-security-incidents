# [Incident Record] NHN Dooray (NHN두레이)

> Summary: Undisclosed. Unlimited verification code attempts, API key exposure.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1112-NHN-DOORAY |
| Target | NHN Dooray |
| Category | Domestic |
| Occurred | 11.12 |
| Disclosed | 11.12 |
| Type | Accounts/keys |
| Damage | Undisclosed |
| Cause | Unlimited verification code attempts, API key exposure |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- This is the incident whose method was disclosed in the most detail during this period.
- Account takeover: In 'Forgot password', the attacker entered verification codes repeatedly until passing verification, then changed the password and logged in [Official]. There appears to have been no limit on verification code attempts [Inferred].
- API key exposure: Separately, some API keys were exposed through an Open API vulnerability, and those keys were used to call the API [Official].
- Night of November 12: attack
- Early morning of November 13: detected; the API was suspended and all keys were revoked [Official].

### Downstream/chain impact and follow-up notices

- 11.16: Dooray customer Osstem Implant (오스템임플란트) also announced internally that employee information for 4,125 accounts at its headquarters, subsidiaries and overseas entities was leaked (Electronic Times report). [Reported]

## 2. Attack Techniques

- According to the notice, the incident window was from around 22:00 on November 12 to the early morning of the 13th. [Official] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, citing Dooray notice)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- On the 13th all service API and Admin API keys were revoked and both APIs were suspended. [Official] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, citing Dooray notice)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- The APIs resumed after 23:10 on the 16th; all existing keys have expired and must be reissued. [Official] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, citing Dooray notice)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- Some customers' project, drive, messenger and calendar work data may have been leaked. [Official] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, citing Dooray notice)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- NHN Dooray said personal information in its own internal files may also have been leaked. [Official] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17, citing Dooray notice)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))
- The number of verification code attempts allowed, the nature of the Open API vulnerability and the number of exposed keys were not disclosed. [Reported] ([Rescana, NHN Dooray account takeover & API key leak (2026.11.17)](https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now))

## 3. Prevention Checkpoints

- **Forgot password:** Limit verification code attempts and invalidate the code when the limit is exceeded. (based on inferred path)
- **Open API keys:** Separate the permissions of service keys and Admin keys, and monitor call volume.
- **Login after reset:** Detect new-device logins right after a password reset.

## References

- Rescana, NHN Dooray account takeover & API key leak (2026.11.17, citing Dooray notice): https://www.rescana.com/post/nhn-dooray-account-takeover-api-key-leak-prepare-now

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
