# [Incident Record] OhioHealth (health system, Ohio, USA)

> Summary: SSNs, record numbers of about 3 million patients and providers. Own and business associate systems breached, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-OHIOHEALTH |
| Target | OhioHealth (health system, Ohio, USA) |
| Category | Overseas |
| Occurred | 7.20~7.24 |
| Disclosed | 12.18 |
| Type | Data leak |
| Damage | SSNs, record numbers of about 3 million patients and providers |
| Cause | Own and business associate systems breached, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- OhioHealth, a health system in Columbus, Ohio, said on December 18 that it is notifying about 3 million patients, physicians and advanced practice providers of a data breach. [Reported]
- From July 20 to 24 an intruder accessed systems of OhioHealth and an unnamed business associate and copied data. It includes names, birth dates, Social Security numbers, provider names and medical record numbers, plus clinical information for some. [Reported]
- It said care was not interrupted and there is no sign of misuse, and is offering free credit monitoring. [Reported]

## 2. Attack Techniques

- Suspicious activity was spotted on July 22, but access continued until July 24. It took until November 2 to confirm that personal data was involved. [Reported] ([Becker's Hospital Review, OhioHealth notifies 3 million patients, providers of data breach (2026.12)](https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/ohiohealth-notifies-3-million-patients-providers-of-data-breach/))
- The intrusion method and vulnerability type are undisclosed. [Reported] ([Becker's Hospital Review, OhioHealth notifies 3 million patients, providers of data breach (2026.12)](https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/ohiohealth-notifies-3-million-patients-providers-of-data-breach/))
- Where we looked: Becker's Hospital Review.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Change isolation procedures so business associate connections are cut the same day anomalies are found.
- **Know where data is:** Inventory which file servers hold Social Security numbers in advance to shorten breach scoping.

## References

- Becker's Hospital Review, OhioHealth notifies 3 million patients, providers of data breach (2026.12.18): https://www.beckershospitalreview.com/healthcare-information-technology/cybersecurity/ohiohealth-notifies-3-million-patients-providers-of-data-breach/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
