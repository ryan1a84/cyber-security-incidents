# [Incident Record] Weverse Company (위버스컴퍼니) (Weverse)

> Summary: 423,000 accounts, internal identifiers and payment history. Abnormal access by an external actor, discovered via an outside tip, vulnerability undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0906-WEVERSE |
| Target | Weverse Company (Weverse) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 9.6 |
| Type | Web service intrusion |
| Damage | 423,000 accounts, internal identifiers and payment history |
| Cause | Abnormal access by an external actor, discovered via an outside tip, vulnerability undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abnormal access by an external actor, discovered via an outside tip, vulnerability undisclosed
- 9.6 night: notice in the CEO's name, 422,584 records leaked by account ID [Official]
- Discovered via an outside tip relayed by KISA; HYBE acknowledged a delayed response [Reported]
- Full review of externally exposed APIs and stronger access control; the attacker was asked to return the data [Official]

## 2. Attack Techniques

- On September 3, KISA contacted Weverse after receiving an outsider's vulnerability report. [Reported] ([Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7)](https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users))
- The target was an API that processes payment information; access control on that API was tightened afterwards. [Reported] ([Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7)](https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users))
- Authorities are investigating on the view that the hacker accessed a payment-related API and extracted the data. [Reported] ([Money Today (머니투데이) (via Supple), Musinsa, Gangnam Unni, Weverse: "this" is where they were breached (2026.9.28)](https://supple.kr/news/cmul7y9r6000m50cgcziuqb0l))
- The company said it would remove internal identifiers from externally exposed data and strengthen its deployment process. [Official] ([Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7)](https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users))
- Classification change (2026-12-15): Initial access path Direct web/API attack (inferred) → Direct web/API attack
- Deep analysis: [deep/INC-2026-0906-WEVERSE_DEEP_EN.md](../../deep/2026/INC-2026-0906-WEVERSE_DEEP_EN.md)

## 3. Prevention Checkpoints

- **Payment API:** Check on the server that the payment history API returns only the requesting account's history. (based on inferred path)
- **Payment API query volume:** Detect bulk payment history queries from a single source before an outside tip arrives.
- **Internal identifiers:** Remove internal identifiers from external API responses.
- Recommendations by Development/Operations/Management: [Deep analysis Chapter 6](../../deep/2026/INC-2026-0906-WEVERSE_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- SBS Biz, HYBE fan platform Weverse leaks 420,000 personal data records (2026.9.7): https://biz.sbs.co.kr/amp/article/20000333058
- Dealsite (딜사이트), HYBE Weverse leaks 420,000 personal data records… confirmed late via outside tip (2026.9.13): https://dealsite.co.kr/articles/168756
- Bitdefender, Weverse data breach affects 422,584 user accounts (2026.9.7): https://www.bitdefender.com/en-us/blog/hotforsecurity/weverse-data-breach-422584-users
- Money Today (via Supple), Musinsa, Gangnam Unni, Weverse: "this" is where they were breached (2026.9.28): https://supple.kr/news/cmul7y9r6000m50cgcziuqb0l

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
