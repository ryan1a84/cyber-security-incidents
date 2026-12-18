# [Incident Record] Veradigm (via vendor/partner, USA)

> Summary: API credentials for healthcare IT company Veradigm's customer service were stolen from a vendor's environment and patient data was copied. Some SSNs included; The Gentlemen claims 3.5 million records.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0908-VERADIGM |
| Target | Veradigm (via vendor/partner, USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 9.8 |
| Type | Data leak |
| Damage | Client organizations' patient personal data leaked, some SSNs included (scale undisclosed) |
| Cause | Patient data copied using API credentials stolen from a vendor's environment |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Veradigm (formerly Allscripts) is a US healthcare IT company. In an 8-K on September 8, it disclosed that some client organizations' patient data was copied due to an incident at an unnamed vendor [Official].
- Some patients' Social Security numbers (SSNs) were included, but not clinical information. The official number of affected people is undisclosed, and The Gentlemen group claimed 3.5 million records [Reported].

## 2. Attack Techniques

- The attacker obtained credentials for Veradigm's customer service API from the vendor's environment and used that API to copy patient data. [Official] ([HIPAA Journal, Veradigm Data Breach (2026.9)](https://www.hipaajournal.com/veradigm-data-breach-2026/))
- The company said only the API was accessed and other systems such as servers and DBs were not breached. [Official] ([HIPAA Journal, Veradigm Data Breach (2026.9)](https://www.hipaajournal.com/veradigm-data-breach-2026/))
- The Gentlemen listed Veradigm on its leak site on September 5, claiming to have taken names, addresses, phone numbers, emails and more, and demanded a ransom. The 3.5 million figure is the attacker's claim. [Claimed] ([HIPAA Journal, Veradigm Data Breach (2026.9)](https://www.hipaajournal.com/veradigm-data-breach-2026/))
- CM Alliance also summarized it as an incident in which the API was accessed with credentials stolen from a vendor. [Reported] ([CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10)](https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026))

## 3. Prevention Checkpoints

- **Vendor API keys:** Apply IP restrictions and short expiry to API credentials given to vendors, and do not let them be kept in plaintext in the vendor's environment.
- **Anomalous API calls:** Immediately block and alert when one credential queries more patient records than usual.
- **Reducing damage:** Remove or mask identifiers such as SSNs from customer service API responses.

## References

- HIPAA Journal, Veradigm Data Breach (2026.9.10): https://www.hipaajournal.com/veradigm-data-breach-2026/
- CM Alliance, Major Cyber Attacks, Data Breaches, Ransomware Attacks: September 2026 (2026.10): https://www.cm-alliance.com/cybersecurity-blog/major-cyber-attacks-data-breaches-ransomware-attacks-september-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 and Appendix C
