# [Incident Record] Yotpo (e-commerce reviews and marketing SaaS, USA/Israel)

> Summary: Names, emails and order data of shoppers at Barnes & Noble, IKEA and other retailers. Unauthorized access to internal Yotpo data systems, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-YOTPO |
| Target | Yotpo (e-commerce reviews and marketing SaaS, USA/Israel) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 12.10 |
| Type | Data leak |
| Damage | Names, emails and order data of shoppers at Barnes & Noble, IKEA and other retailers |
| Cause | Unauthorized access to internal Yotpo data systems, path undisclosed |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- Yotpo told customers on December 10 of third-party claims of access, notified affected merchants on December 12, and said on December 14 that the access was contained. [Official]
- Depending on the store, shopper names, emails, phone numbers and order and product details are included. Yotpo has not said how many stores or shoppers are affected. [Official]
- Barnes & Noble and Paper Source, Filter by Molly-Mae in the UK, Lumene in Finland, Kmart Australia, IKEA, Kathmandu and Rip Curl, and the Liverpool FC store are among those affected. More than 35,000 brands in 100 countries use Yotpo. [Reported]
- In Japan, Casio warned that up to 1,350,867 records may have leaked and Dospara about 900,000 email addresses. [Reported]
- IKEA Japan also warned on 12.25 that about 2.88 million IKEA Family names and emails may have leaked. Reports cite a breached review contractor without naming it; Yotpo is inferred. [Inferred]

## 2. Attack Techniques

- A third party entered internal Yotpo data systems and downloaded merchant data. [Reported] ([CTech, Yotpo breach exposes customer data at Barnes & Noble and retailers across Europe (2026.12)](https://www.calcalistech.com/ctechnews/article/esivr5cyu))
- Yotpo advised merchants to rotate API keys. On December 17 it made MFA mandatory for all customers. It has not said whether keys were the way in. [Official] ([Yotpo, Notice of Security Incident (2026.12)](https://www.yotpo.com/blog/notice-of-security-incident/))
- The intrusion method and vulnerability type are undisclosed. [Official] ([Yotpo, Notice of Security Incident (2026.12)](https://www.yotpo.com/blog/notice-of-security-incident/))
- Where we looked: Yotpo notice, CTech, The Star, BleepingComputer.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Stores that use Yotpo should rotate the API secret and loyalty API key now and review integration scopes.
- **Send less to review vendors:** Do not send phone numbers or detailed order history that review requests do not need.
- **Order-themed phishing:** Prepare customer notices and support scripts for phishing that quotes real order details.

## References

- Yotpo, Notice of Security Incident (2026.12.14): https://www.yotpo.com/blog/notice-of-security-incident/
- CTech, Yotpo breach exposes customer data at Barnes & Noble and retailers across Europe (2026.12.15): https://www.calcalistech.com/ctechnews/article/esivr5cyu
- The Star, Global data breach snares some of the world's biggest brands (2026.12.24): https://www.thestar.com.my/tech/tech-news/2026/12/24/global-data-breach-snares-some-of-the-worlds-biggest-brands
- ITmedia, unauthorized access at Dospara (Japanese) (2026.12.24): https://www.itmedia.co.jp/news/article/2612/24/2000004366/
- Joho Rouei Matome, IKEA Japan (2026.12.26, citing Nikkei): https://jouhourouei.clipmaster.jp/cases/c59c18fb96f6010e

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
