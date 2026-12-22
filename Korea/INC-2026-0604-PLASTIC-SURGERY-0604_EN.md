# [Incident Record] Well-known Korean plastic surgery clinic (name undisclosed, patient data)

> Summary: Patient names, procedure names, before/after photos, partial resident registration numbers. External hacking, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0604-PLASTIC-SURGERY-0604 |
| Target | Well-known Korean plastic surgery clinic (name undisclosed, patient data) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 6.4 |
| Type | External hacking (data leak) |
| Damage | Patient names, procedure names, before/after photos, partial resident registration numbers |
| Cause | External hacking, intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 6.4: It was reported that an analysis by dark web monitoring firm StealthMole (스텔스몰) confirmed that a well-known Korean plastic surgery clinic's patient real names and procedure names, before/after surgery photos and videos, and internal work materials were circulating on the dark web and hacking communities. [Reported]
- 6.4: In a website notice, the clinic said it had confirmed signs that some patients' personal data (names, procedure names, some before/after photos, partial resident registration numbers) had leaked due to an external hacking attack, and that it blocked suspicious IPs and reported to KISA and other relevant authorities. The leak scope has not been determined. [Reported]

## 2. Attack Techniques

- In its notice the clinic said it confirmed signs of a leak from an external hacking attack and blocked suspicious IPs, but the intrusion path and vulnerability were not disclosed. [Reported] ([Dailysecu (데일리시큐), Famous plastic surgery clinic's patient data posted on dark web… real names, surgical records and photos exposed (2026.6.4)](https://www.dailysecu.com/news/articleView.html?idxno=207033))
- The leaked data included folders of before/after progress photos, surgery videos, medical seminar presentations and internal work documents, suggesting it was taken out at the level of a file repository. [Inferred] ([Dailysecu, Famous plastic surgery clinic's patient data posted on dark web… real names, surgical records and photos exposed (2026.6.4)](https://www.dailysecu.com/news/articleView.html?idxno=207033))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu article body (no clinic name, original notice or link)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Review accounts and access rights on clinical photo/video repositories and externally accessible servers, and keep logs that can detect bulk file exfiltration.
- **Cause undisclosed:** Store sensitive data such as surgery photos and resident registration numbers encrypted, and destroy data past its retention period to limit the damage if leaked.

## References

- Dailysecu, Famous plastic surgery clinic's patient data posted on dark web… real names, surgical records and photos exposed (2026.6.4): https://www.dailysecu.com/news/articleView.html?idxno=207033

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
