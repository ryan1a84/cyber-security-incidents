# [Incident Record] NH Investment & Securities (NH투자증권)

> Summary: 5,042 employees and vendor/partner staff, 2,919 customers: names, account numbers, etc. Two rounds of abnormal external access; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-NH-INVEST-SEC |
| Target | NH Investment & Securities |
| Category | Domestic |
| Occurred | 11.28 |
| Disclosed | 12.1 |
| Type | External hacking (path undisclosed) |
| Damage | 5,042 employees and vendor/partner staff, 2,919 customers: names, account numbers, etc. |
| Cause | Two rounds of abnormal external access; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.28: There were two abnormal external access attempts between the 28th and the 30th. [Reported]
- 12.1: The company disclosed a leak of data on 5,102 people, including 5,042 employees and vendor/partner staff (name, employee number, department name) and 60 customers (name, internal customer management number), and reported to the relevant authorities. It explained that resident registration numbers, account numbers and contact details were not leaked and that core business systems were not breached. [Reported]
- 12.2: It found anomalies during its own security monitoring, blocked the IP involved, and filed an amended report with the Financial Services Commission (금융위) and the Financial Supervisory Service (FSS). [Reported]
- 12.4: It confirmed an additional leak of names, account numbers and account types of 2,859 customers, raising the number of affected customers to 2,919. The company said withdrawals or trades are not possible with this information alone. [Reported]

## 2. Attack Techniques

- The company said only that there was abnormal external access and did not disclose the intrusion method or path. [Reported] ([MTN, NH Investment & Securities also hit by hacking… data of 5,042 customers and employees leaked (2026.12.1)](https://news.mtn.co.kr/article/2026120116280451095))
- On 12.2 it caught anomalies in its own security monitoring and blocked the IP involved, and confirmed an additional leak during a detailed inspection. [Reported] ([Business Watch (비즈니스워치), NH Investment & Securities confirms additional hacking data leak... 2,919 affected customers (2026.12.4)](https://news.bizwatch.co.kr/article/market/2026/12/04/0038))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: MTN first report; Business Watch 12.4 report of the additional leak

## 3. Prevention Checkpoints

- **Cause undisclosed:** Fully review external touchpoints and account access logs of internal systems that handle both employee and customer data.
- **Cause undisclosed:** Since additional leaks surfaced even after the first announcement, closely monitor re-accessing IPs and bulk queries for at least several days after blocking.

## References

- MTN, NH Investment & Securities also hit by hacking… data of 5,042 customers and employees leaked (2026.12.1): https://news.mtn.co.kr/article/2026120116280451095
- Business Watch, NH Investment & Securities confirms additional hacking data leak... 2,919 affected customers (2026.12.4): https://news.bizwatch.co.kr/article/market/2026/12/04/0038

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
