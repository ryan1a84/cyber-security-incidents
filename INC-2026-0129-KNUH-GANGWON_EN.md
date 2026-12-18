# [Incident Record] Kangwon National University Hospital

> Summary: Medical imaging (PACS) down for about 2.5 days, disrupting care. Intrusion path undisclosed; attacker demanded bitcoin for recovery (reported).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0129-KNUH-GANGWON |
| Target | Kangwon National University Hospital (강원대학교병원) |
| Category | Domestic |
| Occurred | 1.26 |
| Disclosed | 1.29 |
| Type | Ransomware |
| Damage | Medical imaging (PACS) down for about 2.5 days, disrupting care |
| Cause | Intrusion path undisclosed; attacker demanded bitcoin for recovery (reported) |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Intrusion path undisclosed; attacker demanded bitcoin for recovery (reported)
- Anomaly detected in the early morning of 1.26; reported to the Ministry of Education, the National Intelligence Service and the Gangwon Provincial Police Agency [Official]
- Care maintained by setting up an emergency server; PACS restored to normal at 5 p.m. on 1.28 [Official]
- Bitcoin worth hundreds of millions of KRW demanded; whether patient data was leaked is under investigation [Reported]

## 2. Attack Techniques

- The attack was reported to have paralyzed the hospital's entire internal network. [Reported] ([Dailymedi (데일리메디), University hospitals breached from the start of the year… ransomware fears (2026.1)](https://www.dailymedi.com/news/news_view.php?wr_id=933417))
- A day earlier, Chonnam National University Hospital's PACS was also attacked and briefly stopped. [Reported] ([Dailymedi, University hospitals breached from the start of the year… ransomware fears (2026.1)](https://www.dailymedi.com/news/news_view.php?wr_id=933417))
- Rumors of North Korean involvement circulated but are unconfirmed. [Reported] ([Digital Daily (디지털데일리), Medical sector in turmoil over ransomware attacks (2026.3.6)](https://www.ddaily.co.kr/page/view/2026030615172451738))
- Infected servers were isolated from the network and external access was blocked. [Official] ([Medical Observer (청년의사), Kangwon National University Hospital restores medical imaging system after ransomware attack (2026.1.29)](http://www.docdocdoc.co.kr/news/articleView.html?idxno=3035988))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths to the PACS server and its connections to the internal network.
- **PACS network separation:** Separate PACS from other internal networks to prevent simultaneous outages.

## References

- Medical Observer, Kangwon National University Hospital restores medical imaging system after ransomware attack (2026.1.29): http://www.docdocdoc.co.kr/news/articleView.html?idxno=3035988
- Dailymedi, Kangwon National University Hospital restores medical imaging system after ransomware attack (2026.1.29): https://dailymedi.com/news/news_view.php?wr_id=933443
- Dailymedi, University hospitals breached from the start of the year… ransomware fears (2026.1): https://www.dailymedi.com/news/news_view.php?wr_id=933417
- Digital Daily, Medical sector in turmoil over ransomware attacks (2026.3.6): https://www.ddaily.co.kr/page/view/2026030615172451738

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
