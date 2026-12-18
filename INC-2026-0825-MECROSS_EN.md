# [Incident Record] Mecross (메크로스) (integrated admin system)

> Summary: Names, dates of birth, mobile numbers and CI of marketing opt-in users; number undisclosed. Integrated admin system account taken over, then opt-in list downloaded.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0825-MECROSS |
| Target | Mecross (integrated admin system) |
| Category | Domestic |
| Occurred | 8.22 |
| Disclosed | 8.25 |
| Type | Admin account takeover |
| Damage | Names, dates of birth, mobile numbers and CI of marketing opt-in users; number undisclosed |
| Cause | Integrated admin system account taken over, then opt-in list downloaded |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.22: From 8.22 to 8.23, an external attacker used a stolen integrated admin account to download the list of event participants who had opted in to marketing. [Official]
- 8.24: The leak was confirmed during detailed log analysis. [Official]
- 8.25: The company posted a notice of the leak (name, date of birth, gender, mobile number, CI, access IP) on its website and reported to the PIPC and KISA. It did not disclose the number of people affected. [Official]
- 8.25: It announced measures: blocking external IPs to the admin page, blocking brute force, removing the list download function, and strengthening admin OTP. [Official]

## 2. Attack Techniques

- An external attacker took over an integrated admin system account and downloaded the marketing opt-in list externally. [Official] ([Mecross, [Important] Notice of personal information leak incident (2026.8.25)](https://www.mecross.net/privacy_breach))
- The company did not say how the account was taken over, but as follow-up measures it applied blocking of external IP access to the admin page, brute force blocking, and strengthened two-factor authentication (OTP). [Official] ([Mecross, [Important] Notice of personal information leak incident (2026.8.25)](https://www.mecross.net/privacy_breach))
- The admin screen had a bulk list download function; after the incident this function was removed and the lookup screen was de-identified. [Official] ([Mecross, [Important] Notice of personal information leak incident (2026.8.25)](https://www.mecross.net/privacy_breach))

## 3. Prevention Checkpoints

- **Admin page:** Block external IP access and require two-factor authentication (OTP) so that an account takeover alone is not enough to get in.
- **Detection:** Raise real-time alerts on bulk lookups/downloads by admin accounts and logins from new IPs.
- **Data:** Remove the bulk list download function and mask on-screen lookups to reduce how much can be taken out after a takeover.

## References

- Mecross, [Important] Notice of personal information leak incident (2026.8.25): https://www.mecross.net/privacy_breach
- Mecross, Frequently asked questions (FAQ) (2026.8): https://www.mecross.net/privacy_breach/faq

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
