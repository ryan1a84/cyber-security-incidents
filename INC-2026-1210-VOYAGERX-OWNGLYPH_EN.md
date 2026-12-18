# [Incident Record] VoyagerX (보이저엑스) (handwriting font service OwnGlyph (온글잎))

> Summary: Names, contact details and cash receipt information of font-creation users. An outsider collecting font files also took personal data from the DB.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-VOYAGERX-OWNGLYPH |
| Target | VoyagerX (handwriting font service OwnGlyph) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.10 |
| Type | External DB access (path undisclosed) |
| Damage | Names, contact details and cash receipt information of font-creation users |
| Cause | An outsider collecting font files also took personal data from the DB |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.10: The company first announced the leak of OwnGlyph users' personal data. [Reported]
- 12.12: In an additional notice, it widened the scope to include some participants in the 2023 Galaxy S23 launch event and Wadiz funding, and added the leak of cash receipt issuance information (mobile phone number or business registration number). It corrected the earlier notice's statement that contact details etc. were contained in the font files. [Reported]
- 12.13: The company said the outsider's purpose appeared to be collecting font files and that personal data stored together in the DB was also leaked. It reported to the PIPC and did not disclose the number of affected people. [Reported]

## 2. Attack Techniques

- The company presumed the outsider's purpose was collecting font files rather than personal data, and said personal data stored in the DB alongside the font files was also leaked. [Inferred] ([Dailysecu (데일리시큐), VoyagerX issues additional personal data leak notice on the 12th… even cash receipt issuance information leaked (2026.12.13)](https://www.dailysecu.com/news/articleView.html?idxno=210211))
- After the incident, the company blocked external access to the database and closed the access paths of website features other than font download. The specific access method does not appear in the article. [Reported] ([Dailysecu, VoyagerX issues additional personal data leak notice on the 12th… even cash receipt issuance information leaked (2026.12.13)](https://www.dailysecu.com/news/articleView.html?idxno=210211))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu 12.13 article

## 3. Prevention Checkpoints

- **Cause undisclosed:** If clients connect directly to the DB, switch security rules to default-deny, and separate font files and personal data into different stores/permissions.
- **Cause undisclosed:** Apply rate limits and alerts to repeated bulk downloads by a single actor to catch automated collection early.

## References

- Dailysecu, VoyagerX issues additional personal data leak notice on the 12th… even cash receipt issuance information leaked (2026.12.13): https://www.dailysecu.com/news/articleView.html?idxno=210211

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
