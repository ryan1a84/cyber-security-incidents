# [Incident Record] Central Ohio Primary Care (USA)

> Summary: About 1.35 million people (SSN, financial and health information). Credentials stolen through voice phishing, then files exfiltrated (posted by Chaos).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1020-COPC |
| Target | Central Ohio Primary Care (USA) |
| Category | Overseas |
| Occurred | August (blocked 8.25) |
| Disclosed | 10.20 |
| Type | Ransomware |
| Damage | About 1.35 million people (SSN, financial and health information) |
| Cause | Credentials stolen through voice phishing, then files exfiltrated (posted by Chaos) |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Ohio primary care group COPC announced that patient and employee information was leaked in an August attack [Official]. The number reported to HHS is 1,351,650 people [Reported].
- Ransomware group Chaos listed COPC on its leak site and later removed it [Reported].

## 2. Attack Techniques

- In August the attacker obtained credentials through voice phishing (vishing) and entered internal systems. [Reported] ([HIPAA Journal, Central Ohio Primary Care Physicians Data Breach Affects 1.4 Million Patients (2026.10)](https://www.hipaajournal.com/central-ohio-primary-care-physicians-data-breach/))
- The unauthorized access was detected and blocked on August 25; the files contained names, addresses, SSNs, financial and health information. [Reported] ([HIPAA Journal, Central Ohio Primary Care Physicians Data Breach Affects 1.4 Million Patients (2026.10)](https://www.hipaajournal.com/central-ohio-primary-care-physicians-data-breach/))

## 3. Prevention Checkpoints

- **Help desk:** Verify identity through a separate channel for password reset and MFA re-enrollment requests received by phone.
- **Login detection:** Correlate new-device and new-location logins right after a reset with bulk file access.

## References

- HIPAA Journal, Central Ohio Primary Care Physicians Data Breach Affects 1.4 Million Patients (2026.10.20): https://www.hipaajournal.com/central-ohio-primary-care-physicians-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
