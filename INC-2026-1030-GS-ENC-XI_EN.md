# [Incident Record] GS Engineering & Construction (GS건설) (Xi community facility reservation management system)

> Summary: Residents' names, contact numbers, addresses, passwords, RF card numbers, etc. Unauthorized external access to the reservation management system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1030-GS-ENC-XI |
| Target | GS Engineering & Construction (Xi community facility reservation management system) |
| Category | Domestic |
| Occurred | 10.28 |
| Disclosed | 10.30 |
| Type | Unauthorized access (path undisclosed) |
| Damage | Residents' names, contact numbers, addresses, passwords, RF card numbers, etc. |
| Cause | Unauthorized external access to the reservation management system; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.28: Unauthorized external access to the community facility reservation management system began around 10:15 p.m., and the abnormal access was detected at 11:29 p.m. [Reported]
- 10.30: Customers were notified of a possible leak of names, dates of birth, mobile phone numbers, addresses, member ID numbers, passwords, admin IDs, RF card numbers, etc., and the relevant authorities were notified. The company said it did not collect resident registration numbers, bank accounts or card numbers. The scale of damage and affected complexes are under investigation. [Reported]
- 11.11: The Ministry of Science and ICT (MSIT) launched its first ex officio investigation under the amended Network Act, considering the scale of damage and the sensitivity of the data. [Official]
- 11.27: It was reported that resident representatives of about 30 Xi complexes nationwide were discussing a joint response. [Reported]

## 2. Attack Techniques

- Unauthorized access to the community facility reservation management system came from an external IP; the company said it blocked that IP and applied security policies. The intrusion path and vulnerability were not disclosed. [Reported] ([iNews24 (아이뉴스24), GS E&C apartment community system hacked… residents' personal information leaked (2026.10.30)](https://inews24.com/view/2021055))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: iNews24; The Fact; Special Times; Policy Briefing (the body of the MSIT press release is an attachment); 2 web searches

## 3. Prevention Checkpoints

- **Cause undisclosed:** Prioritize checking multi-factor authentication on admin accounts of each complex's community and reservation websites, externally exposed admin pages, and the access paths of outsourced operators.
- **Cause undisclosed:** Require residents who use passwords to reset them, and assess and announce per complex whether RF card numbers need to be reissued.

## References

- iNews24, GS E&C apartment community system hacked… residents' personal information leaked (2026.10.30): https://inews24.com/view/2021055
- The Fact (더팩트), Xi residents demand measures over GS E&C hacking… discuss joint response (2026.11.27): https://news.tf.co.kr/read/economy/2394368.htm
- Special Times (스페셜타임스), MSIT launches ex officio investigation into GS E&C apartment system intrusion (2026.11.11): https://www.specialtimes.co.kr/news/articleView.html?idxno=484525
- Ministry of Science and ICT, MSIT launches ex officio investigation into GS Engineering & Construction intrusion incident (2026.11.11): https://m.korea.kr/briefing/pressReleaseView.do?newsId=156788823

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
