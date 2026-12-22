# [Incident Record] Dongsung Pharmaceutical (동성제약)

> Summary: Customer names, phone, safe numbers, emails, addresses; scale undisclosed. April unauthorized download found during file server ransomware investigation; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-DONGSUNG-PHARM |
| Target | Dongsung Pharmaceutical |
| Category | Domestic |
| Occurred | Around 4.21 (leak), 12.14 (ransomware confirmed) |
| Disclosed | 12.18 |
| Type | Ransomware and unauthorized file server access |
| Damage | Customer names, phone, safe numbers, emails, addresses; scale undisclosed |
| Cause | April unauthorized download found during file server ransomware investigation; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-19 |

## 1. Incident Overview

- Around 4.21: Someone accessed the internal file server from outside without authorization and downloaded files containing customer personal data. [Reported]
- 12.14: The company confirmed a ransomware infection of the file server, and log analysis revealed the April leak. [Reported]
- 12.18: It notified victims. The 5 items are name, phone number, safe number, email and address, varying by person; the scale was not disclosed. [Reported]
- It isolated the infected server, inspected all work PCs and reported to KISA. [Reported]

## 2. Attack Techniques

- The intrusion path and any further damage are under investigation. The April unauthorized access went unnoticed for 8 months and was found during the ransomware investigation. [Reported] ([Boannews, Dongsung Pharmaceutical personal data leak... 8-month-old leak also found while investigating ransomware infection (2026.12.19)](https://www.boannews.com/news/articleView.html?idxno=148110))
- Whether the April access and the December ransomware were by the same attacker has not been disclosed. [Reported]
- Where we looked: Boannews report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Close external access paths to the file server (remote access, share settings) and re-grant account permissions.
- **Detection:** Log bulk downloads from the file server and review them regularly. This time it was found only 8 months later.
- **Damage reduction:** Keep customer personal data in an access-controlled DB, not on a file server.

## References

- Boannews (보안뉴스), Dongsung Pharmaceutical personal data leak... 8-month-old leak also found while investigating ransomware infection (2026.12.19): https://www.boannews.com/news/articleView.html?idxno=148110

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
