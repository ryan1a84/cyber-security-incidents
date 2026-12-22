# [Incident Record] Square Enix (스퀘어 에닉스) (Japan)

> Summary: Unauthorized logins to some accounts. Credential stuffing.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1019-SQUARE-ENIX |
| Target | Square Enix (Japan) |
| Category | Overseas Game Company |
| Occurred | 10.19 |
| Disclosed | 10.19 |
| Type | - |
| Damage | Unauthorized logins to some accounts |
| Cause | Credential stuffing |
| Impact Scale | - |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Account attacks: Square Enix faced credential stuffing [Reported]; Jagex reset authentication tokens for all accounts because authentication token data may also have been accessed [Official].

## 2. Attack Techniques

- The target was Square Enix accounts used for "Final Fantasy XIV" [Official] ([GameBusiness.jp, FF14: Square Enix posts "Beware of unauthorized access and account management" (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))
- Login attempts used email (or account ID) and password combinations leaked from other services [Official] ([GameBusiness.jp, FF14: Square Enix posts "Beware of unauthorized access and account management" (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))
- The company said its own security and databases were not directly breached [Official] ([Kotaku, Capcom and Square Enix Suffer Online Attacks As Hackers Access Player Data (2026.10.23)](https://kotaku.com/capcom-and-square-enix-suffer-online-attacks-as-hackers-access-player-data-2000749070))
- Logins to suspected compromised accounts were restricted, and unlock instructions were sent to the registered email [Official] ([GameBusiness.jp, FF14: Square Enix posts "Beware of unauthorized access and account management" (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))
- The company said it would consider a bulk password reset for all accounts if unauthorized access increased [Official] ([GameBusiness.jp, FF14: Square Enix posts "Beware of unauthorized access and account management" (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))
- It recommended using a one-time password (OTP) software token as a countermeasure against keyloggers [Official] ([GameBusiness.jp, FF14: Square Enix posts "Beware of unauthorized access and account management" (2026.10.19)](https://gamebusiness.jp/article/2026/10/19/28372.html))

## 3. Prevention Checkpoints

- **Login attempts:** Rate-limit leaked-credential attempts (credential stuffing) per IP and device.
- **Game accounts:** Apply two-step authentication to logins from new devices.

## References

- GameBusiness.jp, FF14: Square Enix posts "Beware of unauthorized access and account management" (2026.10.19): https://gamebusiness.jp/article/2026/10/19/28372.html
- Kotaku, Capcom and Square Enix Suffer Online Attacks As Hackers Access Player Data (2026.10.23): https://kotaku.com/capcom-and-square-enix-suffer-online-attacks-as-hackers-access-player-data-2000749070

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
