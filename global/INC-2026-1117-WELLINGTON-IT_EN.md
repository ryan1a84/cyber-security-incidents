# [Incident Record] About 40 Irish Credit Unions via Wellington IT (Ireland)

> Summary: Payee account information saved by members (IBANs, addresses, etc.). Exploitation of a vulnerability in the supplier's online banking platform.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1117-WELLINGTON-IT |
| Target | About 40 Irish Credit Unions via Wellington IT (Ireland) |
| Category | Overseas |
| Occurred | 10.2–10.4 |
| Disclosed | 11.17 |
| Type | Supply chain |
| Damage | Payee account information saved by members (IBANs, addresses, etc.) |
| Cause | Exploitation of a vulnerability in the supplier's online banking platform |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Wellington IT, an online banking supplier used by about 40 Irish credit unions (about a quarter of all), was breached, exposing payee information saved by members [Official].
- It said passwords, PINs, login information and account balances were not affected [Official]. A minister criticized the notification as late.

## 2. Attack Techniques

- The attacker exploited a vulnerability in the supplier's online banking platform on October 2–4, and the vulnerability was closed on October 6. [Reported] ([The Register, Cyberattack on service provider exposes payee data at 40 Irish credit unions (2026.11)](https://www.theregister.com/security/2026/11/19/cyberattack-on-service-provider-exposes-payee-data-at-40-irish-credit-unions/5310979))
- Exposed items are payee names and nicknames, BIC, IBAN, payment reference and payee address, linked to the member who created them. [Official] ([The Register, Cyberattack on service provider exposes payee data at 40 Irish credit unions (2026.11)](https://www.theregister.com/security/2026/11/19/cyberattack-on-service-provider-exposes-payee-data-at-40-irish-credit-unions/5310979))
- Because payee information came out linked to members, we judged it to be an authorization flaw allowing other members' records to be queried. The vulnerability type was not disclosed. [Inferred]

## 3. Prevention Checkpoints

- **Payee API:** Verify on the server that the member ID in a lookup request matches the session member. (based on inferred path)
- **Anomalous lookups:** Block a session that reads payee lists of multiple members.
- **Notification:** Set a contractual deadline for the supplier to notify client financial institutions of a breach immediately.

## References

- The Register, Cyberattack on service provider exposes payee data at 40 Irish credit unions (2026.11.19): https://www.theregister.com/security/2026/11/19/cyberattack-on-service-provider-exposes-payee-data-at-40-irish-credit-unions/5310979

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
