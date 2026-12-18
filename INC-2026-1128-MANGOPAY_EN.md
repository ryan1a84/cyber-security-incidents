# [Incident Record] MP Solutions (엠피솔루션스) (Mangopay (망고페이) Payment and Billing Service)

> Summary: 1,429 payment/billing customers, 400 merchant accounts. Intrusion via a server vulnerability; admin account takeover via a password-recovery flaw.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1128-MANGOPAY |
| Target | MP Solutions (Mangopay Payment and Billing Service) |
| Category | Domestic |
| Occurred | 11.16 |
| Disclosed | 11.28 |
| Type | Server vulnerability / admin account takeover |
| Damage | 1,429 payment/billing customers, 400 merchant accounts |
| Cause | Intrusion via a server vulnerability; admin account takeover via a password-recovery flaw |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.16: From around 19:00 to around 3:00 on the 17th, an outsider intruded via a server vulnerability and took 2,864 payment records (including partially masked card numbers) of 836 customers of 3 merchants. [Reported]
- 11.26: During a server inspection, files left by the outsider were found, and on the morning of the 27th the leak of payment records was confirmed. [Reported]
- 11.27: From around 15:00 to around 23:00, an outsider used a flaw in the password-recovery function to change the admin account password and viewed billing and payment records of 604 customers of 193 merchants, 400 accounts of about 366 merchant members, and representative information of 517 merchants and business partners. [Reported]
- 11.28: The second intrusion was detected through an account-change alert and reported to the PIPC and KISA; text notifications to victims were completed on 12.1. Excluding 11 duplicates, there are 1,429 payment/billing customers. [Reported]
- 12.3: The company said it separated admin functions from the website, added login attempt limits and identity verification for password recovery, and was fully overhauling the merchant management system. [Reported]

## 2. Attack Techniques

- The first intrusion used a vulnerability in the Mangopay server, and files left by the outsider were found during a server inspection. The vulnerability type was not disclosed. [Reported] ([Dailysecu (데일리시큐), [Exclusive] Mangopay hacked twice… personal information of 1,429 payment/billing customers leaked (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209879))
- In the second intrusion, a flaw in the password-recovery function was used to change the admin account password, followed by changing the password and permissions of one affiliate account. [Reported] ([Dailysecu, [Exclusive] Mangopay hacked twice… personal information of 1,429 payment/billing customers leaked (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209879))
- The first intrusion was found only after nearly ten days, while the second was detected the next day through an admin account change alert. [Reported] ([Dailysecu, [Exclusive] Mangopay hacked twice… personal information of 1,429 payment/billing customers leaked (2026.12.1)](https://www.dailysecu.com/news/articleView.html?idxno=209879))
- The company moved the admin functions on the website to a separate management system and strengthened identity verification for password recovery. [Reported] ([Dailysecu, Mangopay separates admin system after successive hacks… full overhaul of merchant management system (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209914))

## 3. Prevention Checkpoints

- **Password recovery:** Allow resets only via a one-time token sent to the registered contact, and remove admin accounts from the external reset function entirely.
- **Admin functions:** Separate the admin console from the service website, put it behind allowed IPs and two-step authentication, and get real-time alerts on account and permission changes.
- **Server integrity:** Monitor creation of new files in web directories to avoid discovering an intrusion ten days late, as with the first intrusion.

## References

- Dailysecu, [Exclusive] Mangopay hacked twice… personal information of 1,429 payment/billing customers leaked (2026.12.1): https://www.dailysecu.com/news/articleView.html?idxno=209879
- Dailysecu, Mangopay separates admin system after successive hacks… full overhaul of merchant management system (2026.12.3): https://www.dailysecu.com/news/articleView.html?idxno=209914

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
