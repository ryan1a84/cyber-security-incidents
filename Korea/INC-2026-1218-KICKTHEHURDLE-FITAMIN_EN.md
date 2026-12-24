# [Incident Record] Kick the Hurdle (킥더허들) (personalized supplements Fitamin)

> Summary: All member data, 16-digit card numbers of subscribers, medical history of consulted customers; scale undisclosed. Entry through a flaw and admin account; card numbers decrypted and leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-KICKTHEHURDLE-FITAMIN |
| Target | Kick the Hurdle (킥더허들) (personalized supplements Fitamin) |
| Category | Domestic |
| Occurred | 12.03–12.08 |
| Disclosed | 12.18 |
| Type | Flaw and admin account abuse |
| Damage | All member data, 16-digit card numbers of subscribers, medical history of consulted customers; scale undisclosed |
| Cause | Entry through a flaw and admin account; card numbers decrypted and leaked |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.3–12.8: Data leaked. The attacker stayed connected until 12.14. [Reported]
- 12.14: It was noticed about 8 p.m. and blocked. The notice came on 12.18. Expiry dates, CVC and resident numbers were not included. [Reported]

## 2. Attack Techniques

- A system flaw and an admin account were abused. The company said it removed malicious files, so files had been planted on the server. [Reported] ([GlobalE (글로벌E) report (2026.12.19)](https://www.globale.co.kr/news/articleView.html?idxno=42355))
- Encrypted card numbers left in decrypted form. The key or decryption function may have been usable from the same server. [Inferred]
- Where we looked: GlobalE (글로벌E) report.

## 3. Prevention Checkpoints

- **Card numbers:** Store only billing keys from the payment provider, and keep decryption keys on separate hardware.
- **Admin accounts:** Require MFA and IP limits, and block execution in upload folders. (based on inferred path)

## References

- GlobalE (글로벌E) report (2026.12.19): https://www.globale.co.kr/news/articleView.html?idxno=42355

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
