# [Incident Record] Jones Day (law firm, US)

> Summary: Intrusion via phishing; past files related to about 10 clients leaked. USD 13 million demanded.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0406-JONES-DAY |
| Target | Jones Day (law firm, US) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 4.6 |
| Type | Data theft extortion |
| Damage | Some past files related to about 10 clients leaked |
| Cause | Phishing intrusion followed by Silent Ransom Group extortion |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Overseas (Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Major US law firm Jones Day confirmed a limited breach from a phishing attack [Reported]. Old files related to about 10 clients were taken, and Silent Ransom Group demanded USD 13 million [Reported].

## 2. Attack Techniques

- On April 6 it was reported that Jones Day confirmed a limited breach resulting from a phishing attack. [Reported] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))
- The scope of the leak was some past files related to about 10 clients, and the attack group demanded USD 13 million. [Reported] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))
- The method was to take data without encrypting files and then extort. [Inferred] ([BlackFog, The State of Ransomware: April 2026 (2026.4 roundup)](https://blackfog.com/the-state-of-ransomware-april-2026))

## 3. Prevention Checkpoints

- **Phishing response:** Combine employee phishing and callback phishing training with blocking installation of remote access tools. (based on inferred path)
- **Document repository:** Move closed matter files to separate archives to reduce access, and detect bulk downloads.

## References

- BlackFog, The State of Ransomware: April 2026 (2026.4 roundup): https://blackfog.com/the-state-of-ransomware-april-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
