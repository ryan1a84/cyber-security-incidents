# [Incident Record] KT Cloud (KT클라우드) (groupware BizOffice)

> Summary: About 77,000 emails and about 300 records such as mobile numbers viewed. SQL injection on groupware built and run by a partner company.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-KTCLOUD-BIZOFFICE |
| Target | KT Cloud (KT클라우드) (groupware BizOffice) |
| Category | Domestic |
| Occurred | 12.18 |
| Disclosed | 12.21 |
| Type | SQL injection |
| Damage | About 77,000 emails and about 300 records such as mobile numbers viewed |
| Cause | SQL injection on groupware built and run by a partner company |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.18: An outside SQL injection attack occurred. The service has an estimated 2,000 client companies and 80,000 users. [Reported]
- 12.21: The leak was confirmed and customers were notified. The KISA report was reported as 12.23. [Reported]
- 12.23: The company said its security system blocked outbound transfer, so no files left. Non-users whose emails were in user documents may also be notified. [Reported]

## 2. Attack Techniques

- Customer data was viewed through SQL injection. The company attributed it to a flaw in a solution built and run by a partner. [Reported] ([Bloter, KT Cloud groupware hack leaks personal data (2026.12.23)](https://www.bloter.net/news/articleView.html?idxno=682273))
- The company described the abnormal access to an internal system reported on 12.18 as separate from customer services. [Reported] ([EconomyScience, KT Cloud blocks abnormal access to internal system early (2026.12.18)](https://www.e-science.co.kr/news/articleView.html?idxno=142671))
- Where we looked: MyDaily, Dealsite, Bloter, EconomyScience.

## 3. Prevention Checkpoints

- **Partner solutions:** Test partner SaaS sold under your own name for flaws before launch.
- **Queries:** Use parameterized queries only and block bulk lookups.

## References

- MyDaily, KT Cloud confirms unauthorized viewing of customer data (2026.12.23): https://www.mydaily.co.kr/page/view/2026122318550450113
- Dealsite, KT Cloud BizOffice breached (2026.12.23): https://dealsite.co.kr/articles/175230
- Bloter, KT Cloud groupware hack leaks personal data (2026.12.23): https://www.bloter.net/news/articleView.html?idxno=682273
- EconomyScience, KT Cloud blocks abnormal access to internal system early (2026.12.18): https://www.e-science.co.kr/news/articleView.html?idxno=142671

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
