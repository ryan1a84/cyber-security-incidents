# [Incident Record] Jagex (RuneScape, UK)

> Summary: Undisclosed; possible access to OTP token information. Unauthorized access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1128-JAGEX |
| Target | Jagex (RuneScape, UK) |
| Category | Overseas Game Company |
| Occurred | 11.28 |
| Disclosed | 11.28 |
| Type | - |
| Damage | Undisclosed; possible access to OTP token information |
| Cause | Unauthorized access, path undisclosed |
| Impact Scale | - |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Account attacks: Square Enix faced credential stuffing [Reported]; Jagex reset authentication tokens for all accounts because authentication token information may have been accessed [Official].

## 2. Attack Techniques

- Potentially leaked items are emails, hashed passwords and authenticator token information. [Official] ([BleepingComputer, RuneScape devs warn players to change passwords (2026.11.30)](https://bleepingcomputer.com/news/security/runescape-devs-warn-players-to-change-their-passwords-after-breach))
- One analysis says the token information is likely the TOTP shared secret (seed) (not confirmed by the company). [Inferred] ([Start With Identity, Jagex resets RuneScape authenticators (2026.11.28)](https://startwithidentity.com/blog/2026-11-28-jagex-resets-runescape-authenticators-after-breach-exposed-authenticator-token-information/))
- The login servers were taken down right after detection on November 28, causing an outage of about 16 hours. [Reported] ([TechRadar, Jagex reveals data breach (2026.12.1)](https://www.techradar.com/pro/security/runescape-developer-jagex-reveals-data-breach-tells-users-to-change-their-passwords-immediately))
- Authentication tokens for all accounts were reset and login authentication was switched to email codes. [Official] ([BleepingComputer, RuneScape devs warn players to change passwords (2026.11.30)](https://bleepingcomputer.com/news/security/runescape-devs-warn-players-to-change-their-passwords-after-breach))
- Email volume surged to five times normal, and Yahoo and AOL throttled 2FA emails. [Reported] ([TechRadar, Jagex reveals data breach (2026.12.1)](https://www.techradar.com/pro/security/runescape-developer-jagex-reveals-data-breach-tells-users-to-change-their-passwords-immediately))
- The intrusion path, attacker and dwell time were not disclosed. [Reported] ([TechRadar, Jagex reveals data breach (2026.12.1)](https://www.techradar.com/pro/security/runescape-developer-jagex-reveals-data-breach-tells-users-to-change-their-passwords-immediately))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking internal access paths that reach the login servers and the OTP token store.
- **OTP seeds:** Separate token seeds from the account DB and encrypt them with a separate key. (based on inferred path)

## References

- TechRadar, Jagex data breach (2026.12.1): https://www.techradar.com/pro/security/runescape-developer-jagex-reveals-data-breach-tells-users-to-change-their-passwords-immediately
- BleepingComputer, RuneScape devs warn players to change passwords (2026.11.30): https://bleepingcomputer.com/news/security/runescape-devs-warn-players-to-change-their-passwords-after-breach
- Start With Identity, Jagex resets RuneScape authenticators (2026.11.28): https://startwithidentity.com/blog/2026-11-28-jagex-resets-runescape-authenticators-after-breach-exposed-authenticator-token-information/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8 and 4.5
