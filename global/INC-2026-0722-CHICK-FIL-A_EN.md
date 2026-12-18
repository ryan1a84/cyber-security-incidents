# [Incident Record] Chick-fil-A (USA)

> Summary: Credential stuffing against 13,322 membership app accounts. Points balances, last 4 card digits and QR payment codes exposed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0722-CHICK-FIL-A |
| Target | Chick-fil-A (USA) |
| Category | Overseas |
| Occurred | 6.17 |
| Disclosed | 7.22 |
| Type | Account takeover |
| Damage | About 13,000 accounts taken over; points and payment information exposed |
| Cause | Credential stuffing with reused passwords |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- US fast food chain Chick-fil-A reported to a state attorney general that 13,322 membership (Chick-fil-A One) accounts were compromised by credential stuffing [Official].
- Automated login attacks hit the web and mobile app from June 17 to 19, and the damage was confirmed on July 13.
- In 2023, 71,000 people were compromised by the same method. Member apps holding points and balances face the same attacks as game accounts [Inferred].

## 2. Attack Techniques

- Automated tools were run with email/password pairs leaked elsewhere to log in to the web and app. [Official] ([BleepingComputer, Chick-fil-A discloses data breach after credential stuffing attacks (2026.07)](https://www.bleepingcomputer.com/news/security/chick-fil-a-discloses-data-breach-after-credential-stuffing-attacks/))
- Exposed items: name, email, membership number, mobile payment number, QR code, balance, last 4 card digits, and birthday and address if stored. [Official] ([BleepingComputer, Chick-fil-A discloses data breach after credential stuffing attacks (2026.07)](https://www.bleepingcomputer.com/news/security/chick-fil-a-discloses-data-breach-after-credential-stuffing-attacks/))
- 13,322 people per the filing with the Maine attorney general. [Official] ([BleepingComputer, Chick-fil-A data breach affects more than 13,000 customers (2026.07)](https://bleepingcomputer.com/news/security/chick-fil-a-data-breach-affects-more-than-13-000-customers))
- Affected accounts were force-logged out, payment methods removed, and balances restored. [Official] ([BleepingComputer, Chick-fil-A data breach affects more than 13,000 customers (2026.07)](https://bleepingcomputer.com/news/security/chick-fil-a-data-breach-affects-more-than-13-000-customers))

## 3. Prevention Checkpoints

- **Login defense:** Apply bot detection and per-IP/per-device rate limits to the login API, and check against leaked password lists.
- **Payment-linked accounts:** Require additional authentication on new-device logins for accounts with balances or payment methods.
- **Abnormal use:** Block immediately when balance spending or payment method changes across many accounts cluster in a short time.

## References

- BleepingComputer, Chick-fil-A discloses credential stuffing breach (2026.7.22): https://www.bleepingcomputer.com/news/security/chick-fil-a-discloses-data-breach-after-credential-stuffing-attacks/
- BleepingComputer, Chick-fil-A: more than 13,000 affected (2026.7.24): https://bleepingcomputer.com/news/security/chick-fil-a-data-breach-affects-more-than-13-000-customers

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
