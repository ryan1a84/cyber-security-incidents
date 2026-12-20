# [Incident Record] Korea Water Resources Corporation (한국수자원공사, K-water) (e-procurement, HR, local waterworks systems)

> Summary: 15,602 people (85 with resident registration numbers) + signs for about 1,000 waterworks customers. External IP access and an internet service vulnerability were found; the path is under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1218-KWATER |
| Target | Korea Water Resources Corporation (한국수자원공사, K-water) (e-procurement, HR, local waterworks systems) |
| Category | Domestic |
| Occurred | 12.16 (leak confirmed; intrusion time undisclosed) |
| Disclosed | 12.18 |
| Type | Public institution system breach |
| Damage | 15,602 people (85 with resident registration numbers) + signs for about 1,000 waterworks customers |
| Cause | External IP access; emergency fix of an internet service vulnerability; path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported]; dark web post is [Claimed] |
| Record Date | 2026-12-20 |

## 1. Incident Overview

- 12.16: K-water confirmed some data had leaked, blocked the external IP, and applied an emergency security fix to a vulnerability found in an internet service. [Reported]
- 12.18: It announced a leak affecting 15,602 people: 7,173 in the e-procurement system and 8,429 in the HR system. Of these, 85 had resident registration numbers leaked. About 1,000 customers of the local waterworks billing system also showed signs of a leak. [Reported]
- Items: e-procurement 11 (corporate customers’ name, mobile, resident registration number, date of birth, seal data; corporate staff name, affiliation, position, phone, address, email, signature), HR 6 (name, employee number, affiliation, grade, office phone, office email), waterworks 4 (name, customer number, mobile, address). [Reported]
- It said it would examine the access path and attack method with the NIS, the cyber safety center of the Ministry of Climate, Energy and Environment, and outside experts, and would report to the PIPC. [Reported]
- 12.19: An account on an overseas hacking forum claimed to hold more than 200,000 K-water files, including e-procurement documents, signed forms and design drawings. Whether the files exist, when and how they were obtained, and whether they relate to this incident are unconfirmed. [Claimed]

## 2. Attack Techniques

- K-water said it blocked the external IP and applied an emergency fix to an internet service vulnerability. Which service and what vulnerability, and whether the three systems were breached the same way, were not disclosed. [Reported] ([Dailysecu, Report on K-water e-procurement and HR system personal data leak (title unconfirmed) (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210364))
- A vulnerability in an internet-facing service may have been the initial access path. [Inferred]
- The dark web post listed file counts by format (XML 75,998, PDF 61,645, HWP 28,736 and more, 203,335 in total) but gave no proof of access. The account was created in November 2026 and no sale terms were shown. Duplicates may be included, so the figure is not a count of documents or additional victims. [Claimed] ([Dailysecu, [Exclusive] Hacker claims on dark web one day after K-water announced data leak: 200,000+ procurement and design files (2026.12.19)](https://www.dailysecu.com/news/articleView.html?idxno=210365))
- Where we looked: 2 Dailysecu reports, search of Boannews and the K-water website (no further disclosure).

## 3. Prevention Checkpoints

- **Internet services:** Run vulnerability checks on internet-facing e-procurement and billing services, and keep internal systems such as HR unreachable from the internet. (based on inferred path)
- **Resident numbers and signatures:** Reduce resident registration numbers, seals and signature files kept in e-procurement, and encrypt them separately.
- **Leak matching:** Match the dark web file list against bidding and contract records and access logs, and report personal data leaks and facility document leaks separately.

## References

- Dailysecu, Report on K-water e-procurement and HR system personal data leak (title unconfirmed) (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210364
- Dailysecu, [Exclusive] Hacker claims on dark web one day after K-water announced data leak: 200,000+ procurement and design files (2026.12.19): https://www.dailysecu.com/news/articleView.html?idxno=210365

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
