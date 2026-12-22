# [Incident Record] Korea Investment Savings Bank (한국투자저축은행) (Mobile website)

> Summary: Names, dates of birth, mobile numbers and CI of 86,611 customers. Abnormal external transactions on the mobile website; vulnerability undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1124-KOREAINV-SAVINGS |
| Target | Korea Investment Savings Bank (Mobile website) |
| Category | Domestic |
| Occurred | 11.22 |
| Disclosed | 11.24 |
| Type | Web vulnerability |
| Damage | Names, dates of birth, mobile numbers and CI of 86,611 customers |
| Cause | Abnormal external transactions on the mobile website; vulnerability undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.22: For about five hours, from 10:42 p.m. until 3:35 a.m. on the 23rd, abnormal external access exfiltrated the data of 86,433 people. [Reported]
- 11.23: The bank confirmed the leak during a system check, blocked the IPs and access paths, and suspended the related service. [Reported]
- 11.24: It posted an apology. The leaked items are name, date of birth, gender, mobile phone number and connecting information (CI), and it said no financial transaction data was included. [Reported]
- 11.25: In the morning, data of 178 more people leaked, bringing the total to 86,611; many were credit loan applicants. [Reported]

## 2. Attack Techniques

- The leak occurred through abnormal external transactions via the mobile website; the specific vulnerability was not disclosed. [Reported] ([News2day (뉴스투데이), Most Korea Investment Savings Bank leak victims are 'loan applicants'… hacking continues despite regulator inspections (2026.12.3)](https://news2day.co.kr/article/20261202500357))
- Since late September, six savings banks, including Yegaram (예가람), Welcome (웰컴), DB, OK, Hana (하나) and Korea Investment Savings Bank, have reported breaches one after another. [Reported] ([Money Today Network (MTN, 머니투데이방송), Data of 86,000 Korea Investment Savings Bank customers leaked… largest among savings banks (2026.11.25)](https://news.mtn.co.kr/article/2026112519170743814))

## 3. Prevention Checkpoints

- **Mobile website / loan application API:** In lookup functions that return customer data, check on the server that the identity verification result matches the requested customer. (based on inferred path)
- **Detection:** Apply real-time fraud detection to the web channel as well, to catch late-night bulk lookups and retries after an initial block.
- **Reducing damage:** Give customers whose CI and contact details were exposed along with loan application history loan-scam phishing alerts and information on identity theft prevention services.

## References

- MTN, Data of 86,000 Korea Investment Savings Bank customers leaked… largest among savings banks (2026.11.25): https://news.mtn.co.kr/article/2026112519170743814
- News2day, Most Korea Investment Savings Bank leak victims are 'loan applicants'… hacking continues despite regulator inspections (2026.12.3): https://news2day.co.kr/article/20261202500357

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
