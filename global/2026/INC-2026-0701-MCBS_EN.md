# [Incident Record] MCBS (medical billing outsourced processor, US)

> Summary: Breach of a medical billing and revenue cycle management outsourced processor leaked SSNs and treatment information of 1.26 million patients of client healthcare providers. PEAR claims the theft.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0701-MCBS |
| Target | MCBS (medical billing outsourced processor, US) |
| Category | Overseas |
| Occurred | 2025.9.22 |
| Disclosed | 7.1 |
| Type | Data leak |
| Damage | SSNs and treatment information of 1.26 million patients leaked |
| Cause | Unauthorized network access, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- MCBS, a medical billing and revenue cycle management (RCM) outsourced processor in Augusta, Georgia, announced the leak of data of 1,261,464 patients of its client healthcare providers [Official].
- It is a chain incident in which patients of multiple healthcare providers were harmed through one outsourced processor.
- The disclosure date of 7.1 is based on the first report date in CM-Alliance's July roundup. The date of the company's notice could not be confirmed.

## 2. Attack Techniques

- Unauthorized access occurred on September 22–25, 2025 and was detected around September 25. The data review was completed on May 28, 2026. [Official] ([HIPAA Journal, MCBS Cyberattack Data Breach (2026.07)](https://www.hipaajournal.com/mcbs-cyberattack-data-breach/))
- The leaked items are name, address, date of birth, Social Security number, medical history, diagnosis, treatment information and health insurance number. [Official] ([HIPAA Journal, MCBS Cyberattack Data Breach (2026.07)](https://www.hipaajournal.com/mcbs-cyberattack-data-breach/))
- PEAR, which only steals and extorts without encryption, claimed to have taken 3TB and released the data after failing to get a ransom. [Claimed] ([HIPAA Journal, MCBS Cyberattack Data Breach (2026.07)](https://www.hipaajournal.com/mcbs-cyberattack-data-breach/))
- Where we looked: HIPAA Journal, CM-Alliance July roundup. The intrusion method and vulnerability type are undisclosed.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Reduce the scope of patient data the outsourced processor receives to the items needed for billing, and put the retention period in the contract.
- **Bulk exfiltration:** Set up anomaly detection on outbound transfer volume to catch a 3TB-scale exfiltration before it leaves.

## References

- HIPAA Journal, MCBS cyberattack data breach (2026.7.27): https://www.hipaajournal.com/mcbs-cyberattack-data-breach/
- CM-Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks in July 2026 (2026.8): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-in-july-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
