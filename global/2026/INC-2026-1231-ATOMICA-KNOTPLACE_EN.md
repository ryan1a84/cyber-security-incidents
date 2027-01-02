# [Incident Record] ATOMica (facility membership system knotPLACE, used by Yamagata and Ehime prefectures, Japan)

> Summary: 8,802 users: names, birth dates, contacts, login and contract data possibly leaked. Application flaw exploited; image storage misconfigured.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-ATOMICA-KNOTPLACE |
| Target | ATOMica (facility membership system knotPLACE, used by Yamagata and Ehime prefectures, Japan) |
| Category | Overseas |
| Occurred | 12.29 |
| Disclosed | 12.31 |
| Type | Web vulnerability |
| Damage | 8,802 users: names, birth dates, contacts, login and contract data possibly leaked |
| Cause | Application flaw exploited; image storage misconfigured |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.29 about 21:00: Abnormal access was detected. An hour later traces of database theft were found and blocked. [Official]
- 12.31: A notice covered 8,802 users. No card data leak is confirmed. [Official]
- Users of Yamagata's YOZAN Innovation Center and Ehime's E:N BASE (an estimated 29) are included. [Official/Reported]
- At a facility run by Sakura Internet, 137 billing records and 117 photos were affected. [Reported]

## 2. Attack Techniques

- Attackers exploited a flaw in part of the application. Its type is undisclosed. [Official] ([ATOMica, notice on unauthorized access to knotPLACE (Japanese) (2026.12.31)](https://atomica.co.jp/news/wxwrii5d16a))
- Profile image storage was also misconfigured and may have been viewable from outside. [Official] ([ATOMica, notice on unauthorized access to knotPLACE (Japanese) (2026.12.31)](https://atomica.co.jp/news/wxwrii5d16a))
- Where we looked: the ATOMica notice, the Yamagata notice, satimo.org.

## 3. Prevention Checkpoints

- **Image storage:** Turn off public read and serve images only by short-lived signed URLs.
- **Public facilities:** Ask membership system vendors for third-party test results.

## References

- ATOMica, notice on unauthorized access to knotPLACE (Japanese) (2026.12.31): https://atomica.co.jp/news/wxwrii5d16a
- Yamagata Prefecture, YOZAN Innovation Center notice (Japanese) (2026.12.31): https://www.pref.yamagata.jp/110002/yozan-ic/20261231yozan_knotplace.html
- satimo.org, knotPLACE disclosures by facility (Japanese) (2027.1.1): https://satimo.org/2027/01/atomica-knotplace-data-leak-2026/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
