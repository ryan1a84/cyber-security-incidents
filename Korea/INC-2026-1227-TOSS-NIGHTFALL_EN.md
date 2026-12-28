# [Incident Record] Toss (토스) (internal work tools, via DLP vendor Nightfall AI)

> Summary: 4,507 staff of affiliates and partners: names, companies, emails, profile photos. Work tools accessed with an access key stolen from a security vendor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-TOSS-NIGHTFALL |
| Target | Toss (토스) (internal work tools, via DLP vendor Nightfall AI) |
| Category | Domestic |
| Occurred | 12.24 |
| Disclosed | 12.27 |
| Type | Supply chain |
| Damage | 4,507 staff of affiliates and partners: names, companies, emails, profile photos |
| Cause | Work tools accessed with an access key stolen from a security vendor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- 12.24 04:47–09:30: Outsiders accessed internal work tools. Toss learned of it at 17:02 from the vendor notice. [Reported]
- Items differ by person; some include internal numbers or account IDs. Boannews and Korea Economic Daily also list mobile numbers, personal emails and gender; other reports do not. [Reported]
- Toss said there is no sign that its app or financial systems were breached. [Reported]
- This is separate from the September Toss Payments case (INC-2026-0909-TOSS-PAYMENTS). [Inferred]
- A Toss Payments test merchant was also hit the same day (INC-2026-1227-TOSS-PAYMENTS-PAYNOWBIZ). The notices do not say whether the two are linked. [Reported]

## 2. Attack Techniques

- Attackers breached Nightfall AI first and took the access key Toss had entrusted to it, then used it to enter Toss tools. [Reported] ([Daily Secu, Toss leak follows Nightfall AI breach (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210519))
- They viewed the staff list in Slack, and a staff list and some files in Google. [Reported] ([CyberSIXT, Nightfall AI breach: stolen key exposed Toss and partner staff (2026.12.27)](https://cybersixt.com/originals/nightfall-ai-breach-toss))
- Toss cut the integration and revoked the key. How Nightfall was breached and whether other customers were hit are undisclosed. [Reported] ([Daily Secu, Toss leak follows Nightfall AI breach (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210519))
- Where we looked: Daily Secu, CyberSIXT, Boannews, Korea Economic Daily, Korea Credit News. The Toss notice itself was not read.

## 3. Prevention Checkpoints

- **Security SaaS keys:** Limit scope and source IPs even for keys given to DLP and security vendors, and rotate them.
- **Work tools:** Alert when a Slack or Google app token pulls staff lists from an unfamiliar IP.
- **Nightfall customers:** Revoke integration keys and review access logs around 12.24.

## References

- Daily Secu, Toss leak follows Nightfall AI breach (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210519
- CyberSIXT, Nightfall AI breach: stolen key exposed Toss and partner staff (2026.12.27): https://cybersixt.com/originals/nightfall-ai-breach-toss
- Boannews (보안뉴스), 4,507 Toss and partner staff leaked (2026.12.27): https://www.boannews.com/news/articleView.html?idxno=148253
- Korea Economic Daily (한국경제), 4,507 Toss staff leaked (2026.12.27): https://www.hankyung.com/article/202612273869i
- Korea Credit News (한국신용신문), Toss breached again, staff data leaked (2026.12.27): https://www.creditnews.kr/news/articleView.html?idxno=34043

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
