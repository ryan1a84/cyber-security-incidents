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
| Evidence | [Official/Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- 12.24 04:47–09:30: Outsiders accessed internal work tools. Toss learned of it at 17:02 from the vendor notice. [Official]
- Affiliate staff: names, companies, work emails, profile photos and internal numbers. Partner staff: account IDs instead of internal numbers. Items may differ by person. [Official]
- The figure of 4,507 comes from press reports; the notice gives no headcount. Mobile numbers, personal emails and gender, listed by Boannews and Korea Economic Daily, are not in the notice either. [Reported]
- Toss said it has found no sign that its app or financial service systems were breached. It reported the leak to the PIPC and KISA. [Official]
- This is separate from the September Toss Payments case (INC-2026-0909-TOSS-PAYMENTS). [Inferred]
- A Toss Payments test merchant was also hit the same day (INC-2026-1227-TOSS-PAYMENTS-PAYNOWBIZ). The notices do not say whether the two are linked. [Reported]
- 12.30: Nightfall said it detected the breach on 12.23 and that credentials for customer integrations were exposed. The number of customers hit is undisclosed. [Reported]
- Downstream: Endowus, a wealth platform in Singapore. Files left its document store on 12.24, with customer names, emails, brokerage account numbers and investment amounts. The number is undisclosed. [Reported]

## 2. Attack Techniques

- Attackers breached a security solution vendor first and took the access key Toss had given it, then used it to enter internal work tools and view data. [Official] ([Toss, Notice of personal data leak of staff and partner staff (2026.12.27)](https://toss.im/notices/26426))
- Press reports name the vendor as DLP company Nightfall AI. The notice does not name it. [Reported] ([Daily Secu, Toss leak follows Nightfall AI breach (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210519))
- They viewed the staff list in Slack, and a staff list and some files in Google. The notice does not name the tools. [Reported] ([CyberSIXT, Nightfall AI breach: stolen key exposed Toss and partner staff (2026.12.27)](https://cybersixt.com/originals/nightfall-ai-breach-toss))
- Toss cut the integration, revoked the key and blocked suspicious IPs. [Official] ([Toss, Notice of personal data leak of staff and partner staff (2026.12.27)](https://toss.im/notices/26426))
- How Nightfall was breached and whether other customers were hit are undisclosed. [Reported] ([Daily Secu, Toss leak follows Nightfall AI breach (2026.12.27)](https://www.dailysecu.com/news/articleView.html?idxno=210519))
- Where we looked: Toss notice, Daily Secu, CyberSIXT, Boannews, Korea Economic Daily, Korea Credit News.

## 3. Prevention Checkpoints

- **Security SaaS keys:** Limit scope and source IPs even for keys given to DLP and security vendors, and rotate them.
- **Work tools:** Alert when a Slack or Google app token pulls staff lists from an unfamiliar IP.
- **Nightfall customers:** Revoke integration keys and review access logs around 12.24.

## References

- Toss, Notice of personal data leak of staff and partner staff (2026.12.27): https://toss.im/notices/26426
- Daily Secu, Toss leak follows Nightfall AI breach (2026.12.27): https://www.dailysecu.com/news/articleView.html?idxno=210519
- CyberSIXT, Nightfall AI breach: stolen key exposed Toss and partner staff (2026.12.27): https://cybersixt.com/originals/nightfall-ai-breach-toss
- Boannews (보안뉴스), 4,507 Toss and partner staff leaked (2026.12.27): https://www.boannews.com/news/articleView.html?idxno=148253
- Korea Economic Daily (한국경제), 4,507 Toss staff leaked (2026.12.27): https://www.hankyung.com/article/202612273869i
- Korea Credit News (한국신용신문), Toss breached again, staff data leaked (2026.12.27): https://www.creditnews.kr/news/articleView.html?idxno=34043
- Daily Secu, Nightfall statement and Singapore platform hit (2026.12.31): https://www.dailysecu.com/news/articleView.html?idxno=210627

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
