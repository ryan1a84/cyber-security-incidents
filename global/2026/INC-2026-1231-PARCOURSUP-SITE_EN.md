# [Incident Record] Parcoursup information site (university admissions, Higher Education Ministry, France)

> Summary: Names and work emails of site staff and contractors; no applicant data, per the ministry. Breach of the information site; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-PARCOURSUP-SITE |
| Target | Parcoursup information site (university admissions, Higher Education Ministry, France) |
| Category | Overseas |
| Occurred | by 12.27 (inferred) |
| Disclosed | 12.31 |
| Type | Data leak |
| Damage | Names and work emails of site staff and contractors; no applicant data, per the ministry |
| Cause | Breach of the information site; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.31: The attacker released the site database and the ministry confirmed the attack. [Reported]
- Analysis found 66 admin accounts and 65 password hashes. The 2.05 million figure is records, not people. [Reported]
- Applicant accounts run separately and work normally. The site stays down until early in the week of 1.4. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([IT-Connect, Parcoursup information site hacked (French) (2026.12.31)](https://it-connect.fr/parcoursup-piratage-site-information-decembre-2026))
- Where we looked: IT-Connect, Mallory.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Change CMS admin passwords and every external API token stored in the database.
- **Segmentation:** Keep accounts and networks of public sites and application systems apart.

## References

- IT-Connect, Parcoursup information site hacked (French) (2026.12.31): https://it-connect.fr/parcoursup-piratage-site-information-decembre-2026
- Mallory, Parcoursup Public Website Taken Offline (2026.12.31): https://mallory.ai/stories/01a2cb5a-28b2-782a-a271-e30ad3acc90d

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
