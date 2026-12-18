# [Incident Record] Unlimited Technology Systems (UTS, USA)

> Summary: Breach of hospital revenue cycle management software company leaked SSNs, ID copies and diagnosis data of 3.8 million people. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0723-UNLIMITED-TECHNOLOGY-SYSTEMS |
| Target | Unlimited Technology Systems (UTS, USA) |
| Category | Overseas |
| Occurred | 2025.10.5 |
| Disclosed | 7.23 |
| Type | Data leak |
| Damage | SSNs, ID copies and diagnosis data of 3.8 million people leaked |
| Cause | Unauthorized activity in a commercial data center, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- UTS, a revenue cycle and practice management software company in Cincinnati, Ohio, confirmed and disclosed in July 2026 a breach from October 2025 [Official].
- Per its report to HHS OCR, 3,803,750 people were affected. Patients of many healthcare providers were affected through a single company.
- The disclosure date 7.23 is based on HIPAA Journal's first report. The company's notification may be earlier.

## 2. Attack Techniques

- The company's notification said it confirmed "unauthorized activity within a commercial data center" on October 19, 2025. [Official] ([HIPAA Journal, Patient Data Exposed at Ohio Revenue Cycle Management Company (2026.08)](https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/))
- The attacker accessed the network from October 5 to 10, 2025, and may have copied files during that period. [Official] ([HIPAA Journal, Patient Data Exposed at Ohio Revenue Cycle Management Company (2026.08)](https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/))
- The leaked items are names, addresses, contact details, dates of birth, health insurance, Social Security numbers, diagnosis data and scanned ID documents. Full medical records and medical images were not included. [Official] ([HIPAA Journal, Patient Data Exposed at Ohio Revenue Cycle Management Company (2026.08)](https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/))
- No attack group has claimed responsibility. [Reported] ([HIPAA Journal, Patient Data Exposed at Ohio Revenue Cycle Management Company (2026.08)](https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/))
- Where we looked: HIPAA Journal, BlackFog July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check remote management paths and admin accounts of servers placed in commercial data centers.
- **ID copies:** Do not retain scanned ID documents not needed for business, or move them to a separate encrypted store.

## References

- HIPAA Journal, Patient data exposed at Ohio revenue cycle management company (updated 2026.8.6): https://www.hipaajournal.com/patient-data-exposed-ohio-revenue-cycle-management-company/
- BlackFog, The State of Ransomware July 2026 (2026.8): https://www.blackfog.com/the-state-of-ransomware-july-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
