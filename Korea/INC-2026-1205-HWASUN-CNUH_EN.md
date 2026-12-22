# [Incident Record] Chonnam National University Hwasun Hospital (화순전남대학교병원) (internal network)

> Summary: Partial IT outage; whether patient information was leaked is under investigation. Signs of a ransomware attack by an external hacker; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1205-HWASUN-CNUH |
| Target | Chonnam National University Hwasun Hospital (internal network) |
| Category | Domestic |
| Occurred | 12.2 |
| Disclosed | 12.5 |
| Type | Ransomware |
| Damage | Partial IT outage; whether patient information was leaked is under investigation |
| Cause | Signs of a ransomware attack by an external hacker; intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.2: At around 2 p.m., the internal network failed and patient information could not be looked up; while examining the cause, the hospital confirmed signs of a ransomware attack by an external hacker. [Reported]
- 12.5: It was reported that the hospital reported to the relevant authorities, is investigating whether patient personal data was leaked, and that tests, treatment, prescriptions and surgery are operating normally. [Reported]

## 2. Attack Techniques

- Signs of a ransomware attack by an external hacker were found while investigating the cause of the IT outage; the intrusion method, path and ransomware type were not disclosed. [Reported] ([Dailymedi (데일리메디), Hwasun Chonnam National University Hospital hacked… partial IT outage (2026.12.5)](https://dailymedi.com/news/news_view.php?ca_id=2212&wr_id=943383))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailymedi; Kwangju Ilbo (original not found by search); Dailysecu list (no such article); police and KISA announcement on ransomware at medical institutions (12.8, hospital name not mentioned)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First examine remote access (RDP, remote control programs) on infected endpoints and servers and maintenance vendor access records to identify the point of intrusion.
- **Cause undisclosed:** Reduce access permissions to shared folders containing medical data, and put in place offline backups and detection of mass encryption activity.

## References

- Dailymedi, Hwasun Chonnam National University Hospital hacked… partial IT outage (2026.12.5): https://dailymedi.com/news/news_view.php?ca_id=2212&wr_id=943383

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
