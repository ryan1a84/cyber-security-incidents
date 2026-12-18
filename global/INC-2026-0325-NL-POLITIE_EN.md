# [Incident Record] Dutch National Police (Netherlands)

> Summary: The Dutch police suffered a system breach through phishing, but the SOC blocked it quickly.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0325-NL-POLITIE |
| Target | Dutch National Police (Netherlands) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.25 |
| Type | Phishing breach |
| Damage | System breached through phishing; no impact on citizen or investigation data |
| Cause | Phishing attack targeting employees |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On March 25 the Dutch police announced that their systems had been breached through a phishing attack [Official].
- The police said the security operations center (SOC) detected it quickly and blocked the attacker's access, and that citizen and investigation data were not exposed [Official].

## 2. Attack Techniques

- The police said they "were targeted by a phishing attack" and that the impact appeared to be limited. [Official] ([BleepingComputer, Dutch police discloses security breach after phishing attack (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-police-discloses-security-breach-after-phishing-attack/))
- They did not disclose which systems or accounts were breached or whether employee data was exposed. [Reported] ([BleepingComputer, Dutch police discloses security breach after phishing attack (2026.3)](https://www.bleepingcomputer.com/news/security/dutch-police-discloses-security-breach-after-phishing-attack/))

## 3. Prevention Checkpoints

- **Employee phishing:** Apply phishing-resistant MFA to work accounts so that stolen credentials alone cannot log in. (based on inferred path)
- **Fast blocking:** Automate forced session termination and account lockout when suspicious logins are detected.

## References

- BleepingComputer, Dutch police discloses security breach after phishing attack (2026.3.27): https://www.bleepingcomputer.com/news/security/dutch-police-discloses-security-breach-after-phishing-attack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
