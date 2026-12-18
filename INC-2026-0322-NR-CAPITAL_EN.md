# [Incident Record] NR Capital Daebu (앤알캐피탈대부) (customer management server)

> Summary: 39 customers confirmed; credit information of tens of thousands of loan and consultation customers (reported). Malware infection via unauthorized program installed on an employee PC, then server access through it.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0322-NR-CAPITAL |
| Target | NR Capital Daebu (customer management server) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 3.22 |
| Type | Server intrusion after malware infection |
| Damage | 39 customers confirmed; credit information of tens of thousands of loan and consultation customers (reported) |
| Cause | Malware infection via unauthorized program installed on an employee PC, then server access through it |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 3.12: The Financial Security Institute (금융보안원) found the exposure of 39 customers' information on the dark web earlier in the month and notified the Financial Supervisory Service (FSS), which began an on-site inspection on the 12th. [Reported]
- 3.22: It was reported that names, contact numbers, addresses, employers, annual income, credit scores, loan application/approval amounts and account numbers were leaked, and that the company notified the 39 people and reported to KISA. [Reported]
- 3.27: Reports said the data included about 30,000 loan customers and about 50,000–60,000 consultation customers, including resident registration numbers, and that the hacker published part of it while demanding money. [Reported]
- 5.13: The FSS summoned the CEOs of the top 20 lending companies following a string of hacks in the lending sector. [Reported]

## 2. Attack Techniques

- The FSS judged that an employee installed an unauthorized program on a work PC, which became infected with malware, and the hacker accessed the server through this PC. [Reported] ([Money Today (머니투데이), [Exclusive] Lenders hacked too… Leadcorp subsidiary leaks customer credit information (2026.3.23)](https://www.mt.co.kr/finance/2026/03/23/2026032219335457207))
- The leaked data was first found by the Financial Security Institute on a dark web site that trades hacked information. [Reported] ([Money Today, [Exclusive] 'Weak link' lenders also hit by hacking... employers, salaries and bank accounts stolen (2026.3.22)](https://www.mt.co.kr/finance/2026/03/22/2026032210184766200))
- The hacker reportedly published part of the information while demanding money, and released more after negotiations broke down. [Reported] ([New Daily (뉴데일리), "Breached again"… after NR Capital, MSI Daebu too in a 'domino of personal data leaks' (2026.3.27)](https://biz.newdaily.co.kr/site/data/html/2026/03/27/2026032700226.html))
- Afterwards, phishing emails in the lenders' names saying 'send coins and your debt will be forgiven' were spread, and the FSS issued a consumer alert. [Reported] ([Tax Finance News (조세금융신문), 'Debt forgiveness' phishing exploiting lender hacks… FSS consumer alert (2026.3.27)](https://www.tfmedia.co.kr/mobile/article.html?no=203080))

## 3. Prevention Checkpoints

- **Work PCs:** Block installation of unauthorized programs (allowlisting, revoking admin rights) and separate the customer DB server from the business network so a PC infection does not directly lead to server access.
- **Detection:** Monitor bulk queries and abnormal transfers from work PCs to DB servers through EDR and DB access control logs, and subscribe to dark web exposure monitoring.
- **Damage reduction:** Encrypt credit information such as resident registration numbers and accounts, and destroy information past its retention period, such as consultation customers' data.

## References

- Money Today, [Exclusive] 'Weak link' lenders also hit by hacking... employers, salaries and bank accounts stolen (2026.3.22): https://www.mt.co.kr/finance/2026/03/22/2026032210184766200
- Money Today, [Exclusive] Lenders hacked too… Leadcorp subsidiary leaks customer credit information (2026.3.23): https://www.mt.co.kr/finance/2026/03/23/2026032219335457207
- New Daily, "Breached again"… after NR Capital, MSI Daebu too in a 'domino of personal data leaks' (2026.3.27): https://biz.newdaily.co.kr/site/data/html/2026/03/27/2026032700226.html
- Money Today, String of lender hacking incidents... FSS summons lending sector CEOs (2026.5.13): https://www.mt.co.kr/finance/2026/05/13/2026051312164554728
- Tax Finance News, 'Debt forgiveness' phishing exploiting lender hacks… FSS consumer alert (2026.3.27): https://www.tfmedia.co.kr/mobile/article.html?no=203080

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
