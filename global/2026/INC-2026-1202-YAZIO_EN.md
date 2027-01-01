# [Incident Record] Yazio (calorie and diet tracking app, Germany)

> Summary: At least 26.5M users: name, email, birth date, weight, diet goals. Unauthorized access to internal analytics environment, credentials and keys compromised.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-YAZIO |
| Target | Yazio (calorie and diet tracking app, Germany) |
| Category | Overseas |
| Occurred | 11.15 |
| Disclosed | 12.02 |
| Type | Data leak |
| Damage | At least 26.5M users: name, email, birth date, weight, diet goals |
| Cause | Unauthorized access to internal analytics environment, credentials and keys compromised |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Yazio disclosed in a help center post on Dec 2 that it was breached on Nov 15. It found the breach three days later. [Reported]
- A Dec 21 report put the impact at at least 26.5 million users. Exposed data covers names, emails, birth dates, height and weight, diet goals, subscription and invoice details, city and postal code, and data from linked services such as Polar. [Reported]
- The company said passwords, full card numbers and bank account numbers were not taken and that it saw no misuse. Notices were also filed in California and Texas. [Reported]

## 2. Attack Techniques

- The attacker reached an internal data analytics environment. [Reported] ([BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12)](https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users))
- The company replaced compromised credentials and keys and revoked Polar integration tokens. [Reported] ([BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12)](https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users))
- The credential and key replacement suggests stolen keys or accounts may have been used. [Inferred] ([BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12)](https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12)](https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users))
- Where we looked: BleepingComputer (quoting the company notice and letters); the notice itself was not opened.

## 3. Prevention Checkpoints

- **Minimize analytics data:** Keep names and emails out of the analytics store and load only pseudonymized values. (based on inferred path)
- **Shorten key life:** Use short-lived, auto-rotated keys and tokens for analytics and integrations, and restrict source IPs. (based on inferred path)
- **Detect bulk reads:** Alert at once on unusually large queries or exports from the analytics store.

## References

- BleepingComputer, Yazio data breach exposes personal data of 26.5 million users (2026.12.21): https://bleepingcomputer.com/news/security/yazio-data-breach-exposes-personal-data-of-265-million-users

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
