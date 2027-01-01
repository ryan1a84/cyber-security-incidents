# [Incident Record] Hotel Nikko Princess Kyoto (Expedia Admin Account, Japan)

> Summary: OTA (Expedia) admin account takeover used to send fake messages asking booked guests to enter card information.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0319-HOTEL-NIKKO-KYOTO-EXPEDIA |
| Target | Hotel Nikko Princess Kyoto (Expedia Admin Account, Japan) |
| Category | Overseas |
| Occurred | 3.2 |
| Disclosed | 3.19 |
| Type | Account takeover |
| Damage | Booked guest information viewed; scam messages requesting card information sent |
| Cause | Unauthorized login to the Expedia reservation management admin account |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Hotel Nikko Princess Kyoto announced on March 19 that the admin account of its Expedia reservation management system had been accessed illegally [Official].
- The names, phone numbers, stay dates and payment amounts of some guests who booked stays for 2026.3.5–2027.2.27 via Expedia may have been viewed [Official].

## 2. Attack Techniques

- The admin account was used without authorization on March 2, and the attacker impersonated hotel staff and asked for card information via WhatsApp. [Reported] ([ScanNetSecurity, Unauthorized access to Hotel Nikko Princess Kyoto's Expedia admin account; fake messages requesting card information (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/31/54942.html))
- How the admin account was taken over was not disclosed. [Reported] ([ScanNetSecurity, Unauthorized access to Hotel Nikko Princess Kyoto's Expedia admin account; fake messages requesting card information (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/31/54942.html))

## 3. Prevention Checkpoints

- **OTA admin accounts:** Turn on MFA for booking site partner accounts and split shared staff accounts into individual accounts.
- **Guest guidance:** State in advance in booking confirmation emails that the hotel never asks for card information via messenger.
- **Login history checks:** Regularly check the OTA admin console for logins from unfamiliar IPs or countries.

## References

- ScanNetSecurity, Unauthorized access to Hotel Nikko Princess Kyoto's Expedia admin account; fake messages requesting card information (2026.3.31): https://scan.netsecurity.ne.jp/article/2026/03/31/54942.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
