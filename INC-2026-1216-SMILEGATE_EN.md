# [Incident Record] Smilegate (스마일게이트)

> Summary: 6,935 records including users' emails and member ID numbers. Unauthorized external access to an internal system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1216-SMILEGATE |
| Target | Smilegate |
| Category | Domestic Game |
| Occurred | 12.13 |
| Disclosed | 12.16 |
| Type | Unauthorized internal system access |
| Damage | 6,935 records including users' emails and member ID numbers |
| Cause | Unauthorized external access to an internal system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-17 |

## 1. Incident Overview

- 12.13: The company confirmed that an outsider abnormally accessed an internal system and viewed some user data. [Reported]
- 12.16: The company disclosed the leak of users' personal data such as email addresses and member ID numbers. Boannews and Newspim reported 6,935 records. [Reported]
- 12.16: The scope of affected services and whether it reported to the relevant authorities were not disclosed. It was reported that sensitive data was not included. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. There is only the explanation that user data was viewed through unauthorized external access to an internal system. [Reported] ([Dailysecu (데일리시큐), Smilegate internal system hacked… leak of user emails and member ID numbers confirmed (2026.12.16)](https://www.dailysecu.com/news/articleView.html?idxno=210283))
- The company blocked the IPs used in the attack and blocked external access to the system. [Reported] ([Boannews (보안뉴스), Smilegate leaks 6,935 records of user personal data... abnormal access to internal system (2026.12.16)](https://www.boannews.com/news/articleView.html?idxno=148047))
- Where we looked: Dailysecu, Boannews and Newspim reports, web search (Smilegate personal data leak 6,935 records).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Inventory access paths to internal systems reachable from outside (operations tools, admin screens), and block them outside the internal network/VPN.
- **Game company accounts:** Since login attempts may concentrate on the leaked emails, apply login anomaly detection and additional authentication to those accounts.

## References

- Dailysecu, Smilegate internal system hacked… leak of user emails and member ID numbers confirmed (2026.12.16): https://www.dailysecu.com/news/articleView.html?idxno=210283
- Boannews, Smilegate leaks 6,935 records of user personal data... abnormal access to internal system (2026.12.16): https://www.boannews.com/news/articleView.html?idxno=148047
- Newspim (뉴스핌), Smilegate personal data leak incident… 6,935 records including email addresses (2026.12.16): https://www.newspim.com/news/view/20261216000793

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
