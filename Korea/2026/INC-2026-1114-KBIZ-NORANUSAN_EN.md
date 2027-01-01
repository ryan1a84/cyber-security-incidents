# [Incident Record] Korea Federation of SMEs (중소기업중앙회) (Yellow Umbrella (노란우산))

> Summary: 362,000 people; resident and passport numbers and health consultation records confirmed later (extra count undisclosed). Missing authorization check on a lookup screen (inferred).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1114-KBIZ-NORANUSAN |
| Target | Korea Federation of SMEs (Yellow Umbrella) |
| Category | Domestic |
| Occurred | 11.10 |
| Disclosed | 11.14 |
| Type | Web |
| Damage | 362,000 people; resident and passport numbers and health consultation records confirmed later (extra count undisclosed) |
| Cause | Missing authorization check on a lookup screen (inferred) |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- In section 3.8 of the report, it is grouped under the 'Yellow Umbrella and Goodoc' item.
- Yellow Umbrella: third parties' information was queried through a lookup screen on the website, and access control on that screen was strengthened afterwards, so a missing authorization check is suspected. First notice and report on November 14, results announced November 18 [Official/Inferred].
- 12.30, third notice: Leaks of resident, driver license, passport and foreigner registration numbers were also confirmed. Legal, tax, labor and health consultation records and average annual sales are included. This widens the 11.10 incident and is not a new attack. [Reported]
- The second notice said the back digits of resident numbers were encrypted and did not leak. How they leaked and how many more people are affected are undisclosed. [Reported]

## 2. Attack Techniques

- At the first report on November 14, the scale was about 205,000 people. [Official] ([Supple (수플), Yellow Umbrella personal data of 362,000 people leaked [Roundup] (2026.11)](https://supple.kr/news/cmwltzkak1z4atevd19r55a9x))
- A detailed inspection by an external specialist confirmed that a third party queried and took customer and contract information. [Official] ([Supple, Yellow Umbrella personal data of 362,000 people leaked [Roundup] (2026.11)](https://supple.kr/news/cmwltzkak1z4atevd19r55a9x))
- Queried items included even bank account numbers, business registration numbers and payment history. [Official] ([Supple, Yellow Umbrella personal data of 362,000 people leaked [Roundup] (2026.11)](https://supple.kr/news/cmwltzkak1z4atevd19r55a9x))
- After blocking the attack IPs, it analyzed the attack records and strengthened access control on the lookup screen. [Official] ([Supple, Yellow Umbrella personal data of 362,000 people leaked [Roundup] (2026.11)](https://supple.kr/news/cmwltzkak1z4atevd19r55a9x))
- The Korea Federation of SMEs' first notice gave November 11 as the date of abnormal access. [Reported] ([Money Today Network (머니투데이방송), Signs of Yellow Umbrella personal data leak (2026.11.14)](https://news.mtn.co.kr/article/2026111416393615682))
- Deep analysis: [deep/INC-2026-1114-KBIZ-NORANUSAN_DEEP_EN.md](../../deep/2026/INC-2026-1114-KBIZ-NORANUSAN_DEEP_EN.md)

## 3. Prevention Checkpoints

- **Lookup screen:** Verify that the lookup screen returns only the logged-in subscriber's own information. (based on inferred path)
- **Cross-lookups:** Catch, with real-time alerts, patterns where one account queries multiple subscribers. (based on inferred path)
- **Account exposure:** Mask bank account numbers and business registration numbers on the lookup screen.
- Recommendations by Development/Operations/Management: [Deep analysis Chapter 6](../../deep/2026/INC-2026-1114-KBIZ-NORANUSAN_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Supple, Yellow Umbrella personal data of 362,000 people leaked [Roundup] (2026.11): https://supple.kr/news/cmwltzkak1z4atevd19r55a9x
- Money Today Network, Signs of Yellow Umbrella personal data leak (2026.11.14): https://news.mtn.co.kr/article/2026111416393615682
- Naeoe Economic TV, Yellow Umbrella leak extends to resident numbers, passports and health records (2026.12.30): https://www.nbntv.co.kr/news/articleView.html?idxno=4029987
- DailySecu, Yellow Umbrella hack damage widens (2026.12.31): https://www.dailysecu.com/news/articleView.html?idxno=210622

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8 and 4.5
