# [Incident Record] Monash IVF (fertility treatment, Australia)

> Summary: Fertility treatment and health data, some ID, Medicare and bank account data. Website vulnerability exploitation combined with social engineering.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1204-MONASH-IVF |
| Target | Monash IVF (fertility treatment, Australia) |
| Category | Overseas |
| Occurred | Confirmed 12.1–12.2 |
| Disclosed | 12.4 |
| Type | Data leak |
| Damage | Fertility treatment and health data, some ID, Medicare and bank account data |
| Cause | Website vulnerability exploitation combined with social engineering |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Australian fertility treatment company Monash IVF announced the theft of patient health and treatment data in an ASX filing on December 4 [Official].
- Clinical care and the storage of embryos, eggs and sperm were not affected; the number of affected people is being tallied [Official].

## 2. Attack Techniques

- The incident was confirmed on December 1–2 and announced in an ASX filing on December 4. [Official] ([BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12)](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/))
- The attacker accessed systems by exploiting a website vulnerability combined with social engineering techniques. Specifics of the vulnerability and the social engineering method are undisclosed. [Official] ([BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12)](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/))
- Health and treatment data was copied, and for some patients it also included names, contact details, dates of birth, government ID, Medicare numbers, bank accounts and financial data. [Official] ([BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12)](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/))
- The company reported to the OAIC and ACSC; no ransomware group has yet claimed the attack. [Reported] ([BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12)](https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/))

## 3. Prevention Checkpoints

- **Website vulnerabilities:** Check the patch status of patient-facing website components and get external vulnerability assessments regularly.
- **Social engineering:** Strengthen identity verification for impersonation requests aimed at the help desk and staff.
- **Clinical data:** Store treatment records separately from ID and Medicare numbers, and detect bulk queries.

## References

- BleepingComputer, Monash IVF data breach exposes fertility patient data (2026.12.6): https://www.bleepingcomputer.com/news/security/monash-ivf-data-breach-exposes-fertility-patient-data/
- Privacy Guides, Data Breach Roundup (Dec 4 - 10, 2026) (2026.12.11): https://privacyguides.org/news/2026/12/11/data-breach-roundup-dec-4-10-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
