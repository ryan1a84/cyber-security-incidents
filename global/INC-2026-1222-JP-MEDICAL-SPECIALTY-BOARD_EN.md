# [Incident Record] Japanese Medical Specialty Board (registration system, via vendor, Japan)

> Summary: 204,664 doctors: names, contacts, license numbers, passwords; 40 license copies. Cyberattack on the system vendor; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-JP-MEDICAL-SPECIALTY-BOARD |
| Target | Japanese Medical Specialty Board (registration system, via vendor, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.22 |
| Type | Supply chain (vendor) |
| Damage | 204,664 doctors: names, contacts, license numbers, passwords; 40 license copies |
| Cause | Cyberattack on the system vendor; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.22: The board first announced a possible leak. On 12.28 it confirmed the count. [Reported]
- Passwords had been stored without encryption. All were invalidated. [Reported]
- 56,457 people have no contact details on file and cannot be told directly. [Reported]
- On 12.16 a post on a foreign hacker forum offered about 120,000 rows. Whether a sale took place is unconfirmed. [Claimed]

## 2. Attack Techniques

- The vendor's name and the intrusion method are undisclosed. [Reported] ([cybersecurity-jp.com, Specialty board confirms leak of 204,664 doctors (2026.12.28)](https://cybersecurity-jp.com/news/121773))
- Where we looked: cybersecurity-jp.com, Security Measures Lab. The board's own notice was not read.

## 3. Prevention Checkpoints

- **Vendor checks:** Confirm that passwords are hashed before signing, and check again each year.
- **Doctors:** Change society and hospital accounts that share the password first.

## References

- cybersecurity-jp.com, Specialty board confirms leak of 204,664 doctors (2026.12.28): https://cybersecurity-jp.com/news/121773
- Security Measures Lab, Board stored passwords unencrypted (2026.12): https://rocket-boys.co.jp/security-measures-lab/jmsb-204664-doctors-password-storage-medical-license-leak-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
