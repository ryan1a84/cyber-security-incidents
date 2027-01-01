# [Incident Record] Lezhin Comics (레진코믹스)

> Summary: About 3.24 million records. Legacy repository leaked during cloud migration.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-LEZHIN |
| Target | Lezhin Comics |
| Category | Domestic |
| Occurred | Unknown |
| Disclosed | 12.3 |
| Type | Leak during migration |
| Damage | About 3.24 million records |
| Cause | Legacy repository leaked during cloud migration |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- On December 3 the company reported and disclosed that data in a legacy repository was leaked while moving legacy server data to the cloud [Official].
- Whether it was an external intrusion or a repository access/public setting error was not disclosed.
- It is highly likely that the temporary repository for the migration was outside the operational asset inventory [Inferred].

## 2. Attack Techniques

- The leak was found during a recent internal data review, and the company voluntarily reported it to the PIPC on December 3. [Official] ([Money Today (머니투데이) (published on Supple (서플)), Lezhin Entertainment confirms personal data leak (2026.12.3)](https://supple.kr/news/cmx6uy52s98amqv7i65lbk6d8))
- The company said the leaked data was stored in a legacy repository unrelated to the current system. [Official] ([Money Today (published on Supple), Lezhin Entertainment confirms personal data leak (2026.12.3)](https://supple.kr/news/cmx6uy52s98amqv7i65lbk6d8))
- It included 3.24 million records of users who signed up before June 2024 and about 49,000 customer inquiry records. [Official] ([Money Today (published on Supple), Lezhin Entertainment confirms personal data leak (2026.12.3)](https://supple.kr/news/cmx6uy52s98amqv7i65lbk6d8))
- The company said it was re-reviewing its entire data transfer and storage history. [Official] ([Money Today (published on Supple), Lezhin Entertainment confirms personal data leak (2026.12.3)](https://supple.kr/news/cmx6uy52s98amqv7i65lbk6d8))
- Deep analysis: [deep/INC-2026-1203-LEZHIN_DEEP_EN.md](../../deep/2026/INC-2026-1203-LEZHIN_DEEP_EN.md)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check public settings and access permissions of repositories used for cloud migration.
- **Legacy repositories:** Add legacy repositories that have finished migration to the asset inventory and destroy them. (based on inferred path)
- Recommendations by Development/Operations/Management: [Deep analysis Chapter 6](../../deep/2026/INC-2026-1203-LEZHIN_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Money Today (published on Supple), Lezhin Entertainment confirms personal data leak (2026.12.3): https://supple.kr/news/cmx6uy52s98amqv7i65lbk6d8

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
