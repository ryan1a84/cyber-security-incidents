# [Incident Record] Soongsil University (숭실대학교)

> Summary: 31,718 people. External cloud breach; provider undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-SOONGSIL-UNIV |
| Target | Soongsil University |
| Category | Domestic |
| Occurred | 12.5 |
| Disclosed | 12.10 |
| Type | Supply chain (cloud) |
| Damage | 31,718 people |
| Cause | External cloud breach; provider undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- External cloud infrastructure used by the university was breached and server data extracted [Official]
- The sequence was: leak on December 5, provider notification on December 6, and determination of a leak on December 7 [Official].
- The provider's name is undisclosed, and a link to the NHN Cloud incident has not been confirmed [Reported].

## 2. Detailed Analysis (3.3 University Research Administration System (rERP) Chain Breach)

- A standard solution shared by the industry-academic cooperation foundations of multiple universities became the target. Several universities' notices give the same attack time: 06:22 on November 14.
- **Attack method [Reported]:**
  - Normal lookup functions were called repeatedly using authentication sessions and accounts that appear to have been stolen in advance (session theft method undisclosed).
  - With some schools' systems left at the default cap of 500 rows per lookup, the attacker harvested in bulk by rapidly repeating lookups while only varying the conditions. The cap setting was not changed.
  - The attack code bore traces of an AI-based penetration testing tool.
- **Solution and scope [Reported]:**
  - The target was reported to be Webcash (웹케시) rERP.
  - In the Daegu Haany University (대구한의대) case, Webcash detected the attack and notified the school, which became aware of the 06:22 attack 4 hours and 8 minutes later.
  - According to Ministry of Education material (disclosed to the National Assembly), 31 schools were investigated and 68,644 accounts at 18 schools were leaked.
- **Another attack flow [Reported]:** The sequence reconstructed by S2W from files leaked by the attacker.
  1. Vulnerability allowing unauthorized reading of server files
  2. Theft of remote deployment authentication keys and web server configuration files
  3. Web shell installation
  4. Viewing of accounts, permissions and OS
  5. Defacement of some pages
  At 4 schools using the University Accounting Information System, an internal data lookup function that required no login was abused; at one university, a test DB lookup page left on the production server was abused.
- Whether the solution developer itself was breached has not been confirmed. Sookmyung Women's University (숙명여대) said it was notified of the incident by the developer.
- **University measures:** Blocking external access and switching to campus-network-only, VPN, introduction of second-factor authentication, resetting all passwords.

## 3. Attack Techniques

- Dailysecu (데일리시큐) reported, naming the breached cloud as NHN Cloud. [Reported] ([Dailysecu, 31,718 people leaked at Soongsil University in aftermath of NHN Cloud hacking (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210161))
- The leak occurred at 12:08 on December 5, and the provider's notification was received at 10:08 on the 6th. [Reported] ([Dailysecu, 31,718 people leaked at Soongsil University in aftermath of NHN Cloud hacking (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210161))
- Data from the laboratory safety management system and the MetaAdvisor server was exfiltrated. [Official] ([Dailysecu, 31,718 people leaked at Soongsil University in aftermath of NHN Cloud hacking (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210161))
- Suspicions of a link arose because NHN Cloud notified its customers of a breach on December 6–7. [Reported] ([MTN, Soongsil University hacking leaks over 30,000 people… suspected NHN Cloud chain repercussions (2026.12.11)](https://news.mtn.co.kr/article/2026121114114336571))
- Whether the old extracurricular system, which stopped operating in February, was also leaked is under investigation. [Reported] ([Dailysecu, 31,718 people leaked at Soongsil University in aftermath of NHN Cloud hacking (2026.12.11)](https://www.dailysecu.com/news/articleView.html?idxno=210161))

## 4. Prevention Checkpoints

- **Cloud servers:** Verify how far the external cloud provider's administrative access reaches into the university's servers.
- **Own detection:** Set alerts that catch bulk exfiltration of server data before the provider's notification.
- **Decommissioned systems:** Purge the data of the old extracurricular system that stopped in February.

## References

- Dailysecu, Soongsil University cloud provider hacking (2026.12.11): https://www.dailysecu.com/news/articleView.html?idxno=210161
- MTN, Soongsil University hacking leaks over 30,000 people… suspected NHN Cloud chain repercussions (2026.12.11): https://news.mtn.co.kr/article/2026121114114336571

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
