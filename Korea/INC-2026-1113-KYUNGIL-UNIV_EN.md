# [Incident Record] Kyungil University (경일대학교) (staff electronic document system)

> Summary: 3,056 records, staff names, employee numbers, contact details and home addresses. External intrusion into the electronic document system, intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1113-KYUNGIL-UNIV |
| Target | Kyungil University (staff electronic document system) |
| Category | Domestic |
| Occurred | 11.12 |
| Disclosed | 11.13 |
| Type | External intrusion (path undisclosed) |
| Damage | 3,056 records, staff names, employee numbers, contact details and home addresses |
| Cause | External intrusion into the electronic document system, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.12: The first attack on the staff electronic document system came around 8:30 p.m.; the university noticed it at 11:07 p.m. from an anomaly on the login screen. [Reported]
- 11.13: A website notice announced the intrusion; the server was isolated, external access to key systems restricted and passwords changed. [Reported]
- 11.16: The leak was tallied at 3,056 records, including names, employee numbers, departments, extensions, mobile numbers, emails and home addresses; student data and unique identifiers were not directly included. [Reported]
- 12.2: A report said Kyungil University was on a list of universities whose data was claimed to have been stolen on an overseas hacking forum. [Claimed]

## 2. Attack Techniques

- The university said only that it was an external intrusion and did not disclose the intrusion path or vulnerability. [Reported] ([Nocut News (노컷뉴스), Wave of hacking attacks on universities… three universities in Daegu-Gyeongbuk also breached (2026.11.17)](https://www.nocutnews.co.kr/news/6607973))
- The intrusion was detected through anomalies on the system's login screen. [Reported] ([Nocut News, Wave of hacking attacks on universities… three universities in Daegu-Gyeongbuk also breached (2026.11.17)](https://www.nocutnews.co.kr/news/6607973))
- A claim of having obtained Kyungil University data was posted on an overseas hacking forum but has not been verified. [Claimed] ([Maeil Shinmun (매일신문), 18 universities including Inje, Pusan and Chungnam hit by hacking of about 70,000 accounts… (Roundup) (2026.12.2)](https://www.imaeil.com/page/view/2026120214424239566))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Nocut News; Maeil Shinmun; web search (Kyungil University electronic document system hacking)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking whether the electronic document system is exposed externally, whether authentication on login and file viewing can be bypassed, and the admin account access logs.
- **Cause undisclosed:** Warn staff whose home addresses leaked about contact impersonating the university, and keep monitoring whether the data is published on hacking forums.

## References

- Nocut News, Wave of hacking attacks on universities… three universities in Daegu-Gyeongbuk also breached (2026.11.17): https://www.nocutnews.co.kr/news/6607973
- Maeil Shinmun, 18 universities including Inje, Pusan and Chungnam hit by hacking of about 70,000 accounts… (Roundup) (2026.12.2): https://www.imaeil.com/page/view/2026120214424239566

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
