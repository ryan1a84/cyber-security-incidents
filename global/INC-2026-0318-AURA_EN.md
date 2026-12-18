# [Incident Record] Aura (USA)

> Summary: About 900,000 contacts leaked from an identity protection company. Marketing tool account breached through voice phishing of an employee.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0318-AURA |
| Target | Aura (USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.18 |
| Type | Data leak |
| Damage | About 900,000 marketing contacts (including about 35,000 customers) |
| Cause | Account takeover through voice phishing (vishing) targeting an employee |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Identity protection service company Aura confirmed a leak of marketing contacts around March 18 [Official].
- The data came from a marketing tool used by a company it acquired in 2021; of about 900,000 records, about 35,000 are current or former customers [Official].
- ShinyHunters claimed responsibility and published the data [Claimed].

## 2. Attack Techniques

- The company described the cause as "a voice phishing attack targeting an employee". [Official] ([BleepingComputer, Aura confirms data breach exposing 900,000 marketing contacts (2026.3)](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/))
- The leaked items are names, emails, home addresses and phone numbers; it said SSNs, passwords and financial data were not included. [Official] ([BleepingComputer, Aura confirms data breach exposing 900,000 marketing contacts (2026.3)](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/))
- The company did not respond to ShinyHunters' claim that it had breached Okta SSO. [Claimed] ([BleepingComputer, Aura confirms data breach exposing 900,000 marketing contacts (2026.3)](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/))

## 3. Prevention Checkpoints

- **Account takeover via voice phishing:** To guard against phone impersonation targeting the help desk and employees, apply phishing-resistant MFA to SSO and tighten MFA re-enrollment procedures.
- **Acquired company assets:** Inventory the acquired company's marketing tools and data, and delete data not in use.
- **Bulk queries:** Raise alerts on bulk exports from marketing/CRM tools.

## References

- BleepingComputer, Aura confirms data breach exposing 900,000 marketing contacts (2026.3.18): https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
