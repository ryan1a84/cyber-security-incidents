# [Incident Record] Korea Minting and Security Printing Corporation (KOMSCO, 한국조폐공사) (Mobile local gift voucher 'Chak' (착))

> Summary: Some of the names, account numbers, CI and encrypted card numbers of 3,083 users. User data looked up without authorization through an authentication vulnerability in an inter-agency integration API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1114-KOMSCO-CHAK |
| Target | KOMSCO (Mobile local gift voucher 'Chak') |
| Category | Domestic |
| Occurred | 11.13 |
| Disclosed | 11.14 |
| Type | API authentication vulnerability |
| Damage | Some of the names, account numbers, CI and encrypted card numbers of 3,083 users |
| Cause | User data looked up without authorization through an authentication vulnerability in an inter-agency integration API |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.13: Around 9:30 a.m., signs of abnormal access were found in the 'Chak' system; the corporation blocked suspected attack IPs and overseas IP access, halted the affected server's service, and restored it that night. [Reported]
- 11.14: It said the data of 3,083 users (as of 6 a.m. on the 14th) had been looked up without authorization. The items are some of name, date of birth, mobile phone number, account number, CI, email and encrypted card number; 3,072 people had two or fewer items exposed and 11 people had three to four. [Official/Reported]
- 11.14: It reported to KISA and other relevant authorities and notified affected users by text message. [Reported]
- 11.16: The corporation explained that an outsider exploited an authentication vulnerability in an API used for data integration between systems, and said the local currency, Onnuri gift voucher and mobile ID systems are physically separated. [Reported]

## 2. Attack Techniques

- An outsider exploited an authentication vulnerability in an API used by Chak's inter-agency integration history management system to look up user data. [Reported] ([Herald Corporation (헤럴드경제) (English), Personal data of 3,083 users leaked from local gift voucher platform 'Chak' (2026.11.16)](https://mbiz.heraldcorp.com/article/10938658))
- Because the suspected attack IPs included overseas IPs, the corporation blocked all overseas IP access. [Reported] ([Herald Corporation (English), Korea Minting Corp says personal data of 3,083 users leaked (2026.11.14)](https://biz.heraldcorp.com/article/10937115))

## 3. Prevention Checkpoints

- **Integration APIs:** Apply caller authentication and per-request permission checks to inter-agency integration APIs too, and check whether they are exposed externally.
- **Lookup monitoring:** Catch anomalies in lookup counts and origins per API in real time to block unauthorized lookups early.
- **Minimizing responses:** Remove or mask items not needed for the work, such as account numbers, CI and card numbers, from integration responses.

## References

- Herald Corporation (English), Korea Minting Corp says personal data of 3,083 users leaked from mobile gift voucher platform (2026.11.14): https://biz.heraldcorp.com/article/10937115
- Herald Corporation (English), Personal data of 3,083 users leaked from local gift voucher platform 'Chak' (2026.11.16): https://mbiz.heraldcorp.com/article/10938658

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
