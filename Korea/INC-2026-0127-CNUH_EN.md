# [Incident Record] Chonnam National University Hospital (전남대학교병원)

> Summary: Medical imaging (PACS) server paralyzed, reading of images delayed. Malware entered via an administrative department PC; initial intrusion method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0127-CNUH |
| Target | Chonnam National University Hospital |
| Category | Domestic |
| Occurred | 1.26 |
| Disclosed | 1.27 |
| Type | Ransomware |
| Damage | Medical imaging (PACS) server paralyzed, reading of images delayed |
| Cause | Malware entered via an administrative department PC; initial intrusion method undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Malware entered via an administrative department PC; initial intrusion method undisclosed
- Morning of 1.26, PACS server infected with ransomware; image transmission to consulting rooms halted [Reported]
- Server access blocked and malicious files removed, restored the same night; no surgeries cancelled [Reported]
- The hospital said no patient personal data was leaked and is investigating how the intrusion happened [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailymedi (데일리메디) 1.29 and follow-up articles (ransomware strain and path not stated); Digital Daily (디지털데일리) 3.7 (covers only Kangwon National University Hospital); AhnLab ASEC January 2026 ransomware trends (no mention of Korean hospitals); search "Chonnam National University Hospital ransomware PACS infection path"; search: Chonnam National University Hospital ransomware cause circumstances parliamentary audit; Medigate News (메디게이트뉴스) 10.7 article on lawmaker Han Ji-a at the parliamentary audit (incident mentioned only, path not stated)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the administrative department PCs' email and external access paths and their patch status.
- **PACS server:** Block access from administrative department PCs to the PACS server through network separation.

## References

- Dailymedi, Ransomware attack on Chonnam National University Hospital… PACS paralyzed for a time (2026.1.27): https://www.dailymedi.com/news/news_view.php?wr_id=933361
- Newspim (뉴스핌), Chonnam National University Hospital completes ransomware recovery… no personal data leaked (2026.1.27): https://www.newspim.com/news/view/20260127000453

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
