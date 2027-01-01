# [Incident Record] TalentX (recruiting SaaS MyTalent CRM; users incl. Sony and Hitachi, Japan)

> Summary: Over 115,000 job candidates, incl. Sony 88,202 and Mitsui Sumitomo Insurance 21,159. Unauthorized access to MyTalent CRM; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-TALENTX-MYTALENT |
| Target | TalentX (recruiting SaaS MyTalent CRM; users incl. Sony and Hitachi, Japan) |
| Category | Overseas |
| Occurred | 12.20 |
| Disclosed | 12.29 |
| Type | Supply chain |
| Damage | Over 115,000 job candidates, incl. Sony 88,202 and Mitsui Sumitomo Insurance 21,159 |
| Cause | Unauthorized access to MyTalent CRM; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.20: MyTalent CRM was accessed without permission. Clients were told on 12.23–12.24. [Official]
- Names, contacts, birth dates, current employer, salary and career history are covered. Items differ by company. [Official]
- Data that clients had asked to delete was still in the DB: 61,180 people for Sony and 8,725 for Mitsui Sumitomo Insurance. [Official]
- Hitachi (4,711) and Aioi Nissay Dowa Insurance (1,729) are also affected. [Official]

## 2. Attack Techniques

- The intrusion method and flaw type are under investigation. [Official] ([Sony Group, Notice on TalentX unauthorized access (2026.12.29)](https://www.sony.com/ja/SonyInfo/News/ServiceArea/261229/))
- Where we looked: Sony, Mitsui Sumitomo Insurance and Hitachi notices. TalentX's own notice was not read.

## 3. Prevention Checkpoints

- **Deletion checks:** Get proof from the vendor that deleted records are also gone from the DB.
- **Cause undisclosed:** Set a retention limit for candidate data and delete older records automatically.

## References

- Sony Group, Notice on TalentX unauthorized access (2026.12.29): https://www.sony.com/ja/SonyInfo/News/ServiceArea/261229/
- Mitsui Sumitomo Insurance, Notice on TalentX leak (2026.12.29): https://www.ms-ins.com/news/fy2026/pdf/1229_1.pdf
- Hitachi, Notice on TalentX leak (2026.12.29): https://www.hitachi.com/ja-jp/information/articles/2026/1229/
- lifepf.net, Cyber incident summary (2026.12.30, Aioi count): https://lifepf.net/action/consulting/cyber-attack/51951/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
