# [Incident Record] Smilegate Asset Management (스마일게이트자산운용) (Moneytoring, via contractor)

> Summary: 21 customers: emails, member numbers, push tokens, device IDs. Intrusion into the operating contractor's internal system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-SMILEGATE-AM-MONEYTORING |
| Target | Smilegate Asset Management (스마일게이트자산운용) (Moneytoring, via contractor) |
| Category | Domestic |
| Occurred | 12.2 |
| Disclosed | 12.3 |
| Type | Supply chain (vendor) |
| Damage | 21 customers: emails, member numbers, push tokens, device IDs |
| Cause | Intrusion into the operating contractor's internal system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.2: Outsiders entered the contractor's system and reached a data analysis repository. [Reported]
- 12.3 service notice, 12.4 individual notices to 21 customers. Further leaks are being checked. [Reported]
- It said names, phones, resident numbers, passwords and accounts were not included, and the main member DB was normal. [Reported]
- Recorded separately from the game company Smilegate case (INC-2026-1216-SMILEGATE). [Inferred]

## 2. Attack Techniques

- The method, flaw type and contractor name are undisclosed. [Reported] ([NBN TV, Smilegate Asset Management Moneytoring leak (2026.12.27)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029757))
- Where we looked: NBN TV, today-leaked.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Keep raw identifiers out of analysis storage; pseudonymize them.
- **Push tokens:** Reissue leaked tokens to prevent fake notifications.

## References

- NBN TV, Smilegate Asset Management Moneytoring leak (2026.12.27): https://www.nbntv.co.kr/news/articleView.html?idxno=4029757
- today-leaked, Moneytoring leak summary (2026.12.27, citing the company notice): https://today-leaked.web.app/breach/smilegateam-moneytoring-2026-12/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
