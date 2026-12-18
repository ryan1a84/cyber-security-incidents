# [Incident Record] Good Smile Company (굿스마일컴퍼니) (Japan)

> Summary: Up to 2,800 cards, including CVC. Web skimming after admin privileges were hijacked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1023-GOOD-SMILE |
| Target | Good Smile Company (Japan) |
| Category | Overseas Game Company |
| Occurred | 10.19 |
| Disclosed | 10.23 |
| Type | - |
| Damage | Up to 2,800 cards, including CVC |
| Cause | Web skimming after admin privileges were hijacked |
| Impact Scale | - |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abuse of admin functions: At Maruzen (마루잔), a management system function was abused and the emails and passwords of all 1.85 million members were leaked; at Good Smile Company, after admin privileges were taken, card-stealing code was planted on the payment page, exposing the full card numbers and CVCs of 2,800 people [Official].

## 2. Attack Techniques

- The company judged that a vulnerability in part of the site system was exploited to hijack admin privileges. [Official] ([GameBusiness.jp, Possible card information leak at Good Smile Company (2026.10.30)](https://www.gamebusiness.jp/article/2026/10/30/28497.html))
- It stated that the exploited vulnerability differs from the recently reported PHP vulnerability. [Official] ([GameBusiness.jp, Possible card information leak at Good Smile Company (2026.10.30)](https://www.gamebusiness.jp/article/2026/10/30/28497.html))
- Unauthorized access continued from 15:00 on October 19 to around 23:00 on the 22nd. [Official] ([GameBusiness.jp, Possible card information leak at Good Smile Company (2026.10.30)](https://www.gamebusiness.jp/article/2026/10/30/28497.html))
- A malicious program was planted on the card payment page from 13:55 on October 21 to 7:00 on the 23rd. [Official] ([GameBusiness.jp, Possible card information leak at Good Smile Company (2026.10.30)](https://www.gamebusiness.jp/article/2026/10/30/28497.html))
- Detection was made by the system development and maintenance outsourced processor, which notified the company at around 6:00 on October 23. [Official] ([GameBusiness.jp, Possible card information leak at Good Smile Company (2026.10.30)](https://www.gamebusiness.jp/article/2026/10/30/28497.html))
- With no operation logs, the company could not distinguish users who attempted payment from those who only added items to their cart. [Official] ([GameBusiness.jp, Possible card information leak at Good Smile Company (2026.10.30)](https://www.gamebusiness.jp/article/2026/10/30/28497.html))

## 3. Prevention Checkpoints

- **Admin screens:** Move admin functions behind internal IPs and two-factor authentication.
- **Payment page:** Detect payment page script changes immediately with integrity checks.
- **Operation logs:** Keep operation logs that distinguish payment attempts from adding to cart.

## References

- GameBusiness.jp, Possible card information leak at Good Smile Company (2026.10.30): https://www.gamebusiness.jp/article/2026/10/30/28497.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
