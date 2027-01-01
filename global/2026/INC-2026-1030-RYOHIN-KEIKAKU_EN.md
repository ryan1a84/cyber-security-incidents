# [Incident Record] Ryohin Keikaku (MUJI, Japan)

> Summary: Up to about 27.26 million records, full card numbers of about 1.09 million people. Path undisclosed; full card numbers kept after their purpose had ended.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1030-RYOHIN-KEIKAKU |
| Target | Ryohin Keikaku (MUJI, Japan) |
| Category | Overseas |
| Occurred | 10.29 |
| Disclosed | 10.30 |
| Type | Data leak |
| Damage | Up to about 27.26 million records, full card numbers of about 1.09 million people |
| Cause | Path undisclosed; full card numbers kept after their purpose had ended |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Unauthorized access began around 1 a.m. on October 29 and was disclosed on October 30. On November 4 the scope was expanded to online store members and card information [Official].
- Up to about 27.26 million records of MUJI app users (email, date of birth, gender; about 520,000 also including name, address and phone number) may have leaked [Reported].
- Full card numbers, member IDs and dates of birth of about 1.09 million MUJI Card members who joined before July 2021 were also included, and about 345,000 cards are still valid [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Reported] ([Netshop Tantousha Forum (ネットショップ担当者フォーラム), Unauthorized access to MUJI's official app and e-commerce site; full credit card numbers may have leaked (2026.11.6)](https://netshop.impress.co.jp/n/2026/11/06/16992))
- The card numbers were collected before July 2021 to provide MUJI Card-exclusive benefits and remained in internal systems afterwards. [Reported] ([Netshop Tantousha Forum, Unauthorized access to MUJI's official app and e-commerce site; full credit card numbers may have leaked (2026.11.6)](https://netshop.impress.co.jp/n/2026/11/06/16992))
- The card issuer (Saison Card) said unauthorized access began around 1 a.m. on October 29. Expiry dates and security codes were not included. [Reported] ([Netshop Tantousha Forum, Unauthorized access to MUJI's official app and e-commerce site; full credit card numbers may have leaked (2026.11.6)](https://netshop.impress.co.jp/n/2026/11/06/16992))
- Where we looked: Netshop Tantousha Forum report (based on Ryohin Keikaku and Saison Card announcements).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external paths and admin accounts that reach the app and e-commerce member DB.
- **Card numbers past their purpose:** Delete or tokenize card numbers once benefit provision has ended.

## References

- Netshop Tantousha Forum, Unauthorized access to MUJI's official app and e-commerce site; full credit card numbers may have leaked (2026.11.6): https://netshop.impress.co.jp/n/2026/11/06/16992

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
