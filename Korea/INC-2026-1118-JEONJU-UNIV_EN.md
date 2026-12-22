# [Incident Record] Jeonju University (전주대학교) (online liberal arts education service AHA)

> Summary: About 180,000 personal data records, about 25,000 of them including resident registration numbers. Online liberal arts education system hacked; leak path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-JEONJU-UNIV |
| Target | Jeonju University (online liberal arts education service AHA) |
| Category | Domestic |
| Occurred | 11.16 |
| Disclosed | 11.18 |
| Type | Web service hacking |
| Damage | About 180,000 personal data records, about 25,000 of them including resident registration numbers |
| Cause | Online liberal arts education system hacked; leak path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.16: Around 11:42 p.m., the online liberal arts course service system was hacked, leaking about 180,000 personal data records of students, faculty and staff, lifelong education center learners and others (about 25,000 including resident registration numbers). [Reported]
- 11.17: Around 3:50 p.m., the university confirmed the incident, suspended the service and blocked external access, then reported it to the PIPC, KISA and the Ministry of Education. [Reported]
- 11.18: The university issued an apology and notified those affected by text and email. [Reported]

## 2. Attack Techniques

- The university said only that the exact leak path was under investigation, and announced a vulnerability check across all its web services and an automatic blocking system for hacking attempts. [Reported] ([ZDNet Korea (지디넷코리아), Jeonju University online liberal arts system hacked... 180,000 personal data records leaked (2026.11.19)](https://zdnet.co.kr/view?no=20261119103407))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: ZDNet Korea; Byline Network (바이라인네트워크) (roundup of university hacks); university notice (unconfirmed)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check vulnerabilities across all externally exposed web services (liberal arts, portal, lifelong education) and confirm that stored resident registration number fields are minimized and encrypted.
- **University security staff:** Since there were chained attacks on university information systems in the same period, check web logs for bulk queries and web shell traces. (based on inferred path)

## References

- ZDNet Korea, Jeonju University online liberal arts system hacked... 180,000 personal data records leaked (2026.11.19): https://zdnet.co.kr/view?no=20261119103407
- Byline Network, Hacking spreads across universities… S2W finds signs of attacks on research administration systems (2026.11.19): https://byline.network/2026/11/19-688/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
