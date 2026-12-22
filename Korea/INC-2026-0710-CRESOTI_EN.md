# [Incident Record] Cresoty (크레소티) (EasyScanner (이지스캐너), PharmDocu (팜다큐))

> Summary: Pharmacist data (some bank accounts) and patient prescription data (encrypted resident registration numbers); scale undisclosed. External intrusion into a prescription scanning/recognition service system; path details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0710-CRESOTI |
| Target | Cresoty (EasyScanner, PharmDocu) |
| Category | Domestic |
| Occurred | 7.1 |
| Disclosed | 7.10 |
| Type | System intrusion |
| Damage | Pharmacist data (some bank accounts) and patient prescription data (encrypted resident registration numbers); scale undisclosed |
| Cause | External intrusion into a prescription scanning/recognition service system; path details undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 7.1: An unidentified attacker broke into the prescription scanning/recognition service (EasyScanner) and PharmDocu-related systems and took some pharmacist and patient data. [Official]
- 7.10: Cresoty posted a notice of the leak on its website and said it had reported it to the Personal Information Protection Commission (PIPC) and KISA. For EasyScanner, affected items are pharmacy name, representative, business registration number, healthcare institution code, contact details, date of birth, address and bank account information; for PharmDocu, dispensing information, patient name, date of birth and encrypted resident registration number. [Official]
- 7.11: The company said it was investigating the exact scope of the leak and that leaked items may differ by individual. [Reported]

## 2. Attack Techniques

- The attacker gained unauthorized access to the prescription scanning/recognition service system; the article only uses the phrase "hacking through the website." [Reported] ([Boannews (보안뉴스), Pharmaceutical purchase-payment service company 'Cresoty' leaks personal data in hack (2026.7.11)](http://www.boannews.com/news/articleView.html?idxno=144643))
- The company said it blocked the unauthorized access path and carried out emergency checks and security hardening, but did not disclose the vulnerability type. [Official] ([Boannews, Pharmaceutical purchase-payment service company 'Cresoty' leaks personal data in hack (2026.7.11)](http://www.boannews.com/news/articleView.html?idxno=144643))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Boannews; reports citing the company notice

## 3. Prevention Checkpoints

- **Cause undisclosed:** Separate the access path between pharmacy-facing web services and the prescription data store, and review externally exposed points.
- **Cause undisclosed:** Strengthen access-log monitoring to detect anomalous lookups and bulk extraction of sensitive prescription data such as resident registration numbers.

## References

- Boannews, Pharmaceutical purchase-payment service company 'Cresoty' leaks personal data in hack (2026.7.11): http://www.boannews.com/news/articleView.html?idxno=144643

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
