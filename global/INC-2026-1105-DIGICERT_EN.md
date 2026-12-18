# [Incident Record] DigiCert (US)

> Summary: Customer contact details and some identity verification documents (licenses, passports, etc.); headcount undisclosed. A system behind VPN was exposed externally during a server migration; self-registration and authorization flaws.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1105-DIGICERT |
| Target | DigiCert (US) |
| Category | Overseas |
| Occurred | Exposed 2025.2, accessed 6.27~7.2 |
| Disclosed | 11.5 |
| Type | Data leak |
| Damage | Customer contact details and some identity verification documents (licenses, passports, etc.); headcount undisclosed |
| Cause | A system behind VPN was exposed externally during a server migration; self-registration and authorization flaws |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Certificate authority DigiCert notified customers that customer data and some identity verification documents were viewed due to the exposure of an internal business system [Official].
- It said customer login credentials and issued certificates are safe [Official].

## 2. Attack Techniques

- During a server migration in February 2025, an internal business system reachable only via VPN was accidentally exposed to the internet. [Official] ([BleepingComputer, DigiCert data breach exposes customer information, identity documents (2026.11)](https://www.bleepingcomputer.com/news/security/digicert-data-breach-exposes-customer-information-identity-documents/))
- The system had a self-registration feature meant for another app, letting outsiders create accounts, and an authorization flaw let those accounts read stored customer records. [Reported] ([BleepingComputer, DigiCert data breach exposes customer information, identity documents (2026.11)](https://www.bleepingcomputer.com/news/security/digicert-data-breach-exposes-customer-information-identity-documents/))
- An unauthorized account was found in June but handled only as an account creation issue; data access on June 27–July 2 was confirmed in a re-investigation on October 19. [Official] ([BleepingComputer, DigiCert data breach exposes customer information, identity documents (2026.11)](https://www.bleepingcomputer.com/news/security/digicert-data-breach-exposes-customer-information-identity-documents/))

## 3. Prevention Checkpoints

- **Server migration:** After migration/reconfiguration, confirm external exposure using a security review checklist.
- **Self-registration:** Turn off self-registration on internal systems, and ensure new accounts are not granted customer data permissions.
- **Incident triage:** When an unauthorized account is found, do not close it as an account issue; also check that account's data access records.

## References

- BleepingComputer, DigiCert data breach exposes customer information, identity documents (2026.11.5): https://www.bleepingcomputer.com/news/security/digicert-data-breach-exposes-customer-information-identity-documents/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
