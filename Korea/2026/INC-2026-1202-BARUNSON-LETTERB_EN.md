# [Incident Record] Barun Company (바른컴퍼니) (letterB, mobile wedding invitations)

> Summary: Names, contact details, gift-money account numbers and photos of grooms, brides and their parents; scale undisclosed. A third party viewed many invitation URLs by automated means and collected the data.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-BARUNSON-LETTERB |
| Target | Barun Company (letterB, mobile wedding invitations) |
| Category | Domestic |
| Occurred | 11.26 |
| Disclosed | 12.2 |
| Type | Automated bulk collection |
| Damage | Names, contact details, gift-money account numbers and photos of grooms, brides and their parents; scale undisclosed |
| Cause | A third party viewed many invitation URLs by automated means and collected the data |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.26: From 11.26 to 30, an unidentified third party accessed many letterB, mobile invitation pages by automated means and collected personal data. [Reported]
- 11.30: The collection was confirmed while analyzing access records, and the access path was blocked. [Reported]
- 12.2: In a website notice (19:44), the company announced the leak of grooms', brides' and parents' names and contact details, gift-money account numbers, ceremony dates/times and venues, and uploaded photos, and reported to the PIPC. Resident registration numbers were not included, and the total number of affected people and invitations was not disclosed. [Reported]
- 12.3: The company advised that reports had been received of customers being contacted via KakaoTalk/text and lured to Telegram. Any link to this leak has not been confirmed. [Reported]

## 2. Attack Techniques

- An unidentified third party used automated means to access many mobile invitation pages and collected the personal data posted on them in bulk. [Reported] ([Boannews (보안뉴스), Barunson Card hacked again... this time from grooms', brides' and parents' contact details to gift-money account numbers leaked (2026.12.3)](https://www.boannews.com/news/articleView.html?idxno=147761))
- The company notice explained that a third party viewed mobile invitation URLs, causing the personal data listed in the invitations to leak externally. [Reported] ([SBS Biz, No. 1 wedding invitation service breached… gift-money accounts, photos and contact details leaked (2026.12.3)](https://biz.sbs.co.kr/amp/article/20000350525))
- The company said it detected the collection through access record analysis on 11.30, blocked the path, and has since strengthened defenses against bulk automated collection of invitations. [Reported] ([Dailysecu, Mass leak of mobile wedding invitation personal data… Barun Company has another security incident in less than two months (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209937))

## 3. Prevention Checkpoints

- **Mobile invitation URLs:** Use random identifiers that are hard to guess or enumerate, and narrow exposure so that gift-money accounts and parents' contact details are visible only to people who received the link. (based on inferred path)
- **Detection:** Apply rate limits and bot detection to invitation views per IP/session, to catch enumeration of many pages within minutes, not days. (based on inferred path)
- **Damage reduction:** Automatically make invitations private/deleted a set period after the ceremony, and immediately send affected people a phishing warning about gift-money accounts.

## References

- Boannews, Barunson Card hacked again... this time from grooms', brides' and parents' contact details to gift-money account numbers leaked (2026.12.3): https://www.boannews.com/news/articleView.html?idxno=147761
- Dailysecu (데일리시큐), Mass leak of mobile wedding invitation personal data… Barun Company has another security incident in less than two months (2026.12.3): https://www.dailysecu.com/news/articleView.html?idxno=209937
- SBS Biz, No. 1 wedding invitation service breached… gift-money accounts, photos and contact details leaked (2026.12.3): https://biz.sbs.co.kr/amp/article/20000350525

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
