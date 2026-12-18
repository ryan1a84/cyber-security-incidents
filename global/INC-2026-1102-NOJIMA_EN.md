# [Incident Record] Nojima (노지마) (consumer electronics retail, Japan)

> Summary: About 7.18 million people, including bank account data of 4,223. Unauthorized access to the member management system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1102-NOJIMA |
| Target | Nojima (consumer electronics retail, Japan) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 11.2 |
| Type | Data leak |
| Damage | About 7.18 million people, including bank account data of 4,223 |
| Cause | Unauthorized access to the member management system; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- On November 2 the company disclosed unauthorized access to the Nojima Online member management system, and in its 2nd update on November 18 raised the number affected to 7,179,818 (about 7.18 million) [Official].
- Name, date of birth, address, phone number, login ID, encrypted password and email leaked, and for 4,223 people, including those using the smartphone buyback site, bank account data was also included [Official].
- Five sites run by an outsourced processor, including campaign forms and event reservations, were also found affected, but the company said a link between the two matters was not confirmed [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The company said only "unauthorized access by a third party." [Official] ([Nojima, Nojima Online unauthorized access 2nd report (2026.11.18)](https://www.nojima.co.jp/wp-content/uploads/2026/11/20261118-2_press_information-1.pdf))
- It said My Number and card data were not stored, so they did not leak. [Official] ([Nojima, Nojima Online unauthorized access 2nd report (2026.11.18)](https://www.nojima.co.jp/wp-content/uploads/2026/11/20261118-2_press_information-1.pdf))
- Where we looked: Nojima 2nd report PDF, ScanNetSecurity report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review access paths to the member management system together with the ancillary sites run by outsourced processors.
- **Bank account data:** Shorten the retention period of bank account data once buyback settlement is complete.

## References

- Nojima, Nojima Online unauthorized access 2nd report (2026.11.18): https://www.nojima.co.jp/wp-content/uploads/2026/11/20261118-2_press_information-1.pdf
- ScanNetSecurity, Unauthorized access to "Nojima Online", about 7 million member records leaked (2026.11.13): https://scan.netsecurity.ne.jp/article/2026/11/13/56774.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
