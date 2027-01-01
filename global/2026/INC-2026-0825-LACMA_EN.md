# [Incident Record] Los Angeles County Museum of Art, LACMA (USA)

> Summary: Notified after investigating a July 2025 breach for more than a year. May include SSNs and medical information.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0825-LACMA |
| Target | Los Angeles County Museum of Art, LACMA (USA) |
| Category | Overseas |
| Occurred | 2025.7.11 |
| Disclosed | 8.25 |
| Type | Data leak |
| Damage | Possible exposure of customers' and employees' names, SSNs, ID documents, medical and insurance information |
| Cause | Network breach, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- In August 2026 LACMA individually notified customers and employees that their information may have been exposed in a July 2025 breach [Official].
- It did not disclose the number of affected people and is providing one year of identity theft protection [Official].

## 2. Attack Techniques

- Suspicious activity began on July 11, 2025, four days before detection, and a network breach was confirmed a month later. [Official] ([BleepingComputer, LACMA breach last year exposed SSNs and medical data (2026.8)](https://www.bleepingcomputer.com/news/security/lacma-data-breach-last-year-exposed-social-security-and-medical-data/))
- Exposed items are name, date of birth, SSN, driver's license/ID number, some bank account and card numbers, health insurance and medical treatment information. [Official] ([BleepingComputer, LACMA breach last year exposed SSNs and medical data (2026.8)](https://www.bleepingcomputer.com/news/security/lacma-data-breach-last-year-exposed-social-security-and-medical-data/))
- Initial results on the exposed data came only at the end of February 2026, and notification went out more than a year after discovery. [Reported] ([BleepingComputer, LACMA breach last year exposed SSNs and medical data (2026.8)](https://www.bleepingcomputer.com/news/security/lacma-data-breach-last-year-exposed-social-security-and-medical-data/))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: BleepingComputer (citing the notice filed with the California Attorney General), Privacy Guides roundup for the fourth week of August.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Cultural institutions too should group file servers holding staff and member SSNs and medical information separately and review their access controls.
- **Damage reduction:** Maintain a data location inventory in normal times so that analysis of exposed data does not drag on for months after a breach is confirmed.

## References

- BleepingComputer, LACMA data breach last year exposed Social Security and medical data (2026.8.25): https://www.bleepingcomputer.com/news/security/lacma-data-breach-last-year-exposed-social-security-and-medical-data/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
