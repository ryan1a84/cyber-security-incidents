# [Incident Record] NAVER Cloud (네이버클라우드) (NKS Kubernetes service for public agencies)

> Summary: Admin emails and phone numbers at about 200 customers; some cluster credentials. NKS accessed with stolen customer API keys; how the keys leaked is undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-NAVER-CLOUD-GOV-NKS |
| Target | NAVER Cloud (네이버클라우드) (NKS Kubernetes service for public agencies) |
| Category | Domestic |
| Occurred | 12.22~12.23 (noticed) |
| Disclosed | 12.25 |
| Type | Unauthorized access |
| Damage | Admin emails and phone numbers at about 200 customers; some cluster credentials |
| Cause | NKS accessed with stolen customer API keys; how the keys leaked is undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-01 |

## 1. Incident Overview

- Abnormal access by an outside attacker was found in NKS for public agencies. Reports differ on the detection date: 12.22 (ZDNet Korea, SEN TV) or 12.23 (Hankyung, Asia Economy). [Reported]
- Outside access was blocked and administrator credentials were destroyed. The PIPC and KISA were told. [Reported]
- 12.25: Temporary keys (STS) of all customers, private and financial included, were disabled and reissue was announced. [Reported]
- Issuing access keys, creating or editing sub accounts and resetting passwords through outside programs were also paused. [Reported]
- The company said users of the agencies' public services were not affected. No link to the December NHN Cloud breach has been confirmed. [Reported]
- Reported 12.28: The attack began at 03:26 on 12.22. The attacker reached NKS with customer API keys obtained in an unknown way. The company puts the impact at admin accounts of about 200 customers. [Reported]
- Downstream: Mindlogic, an AI platform vendor for universities. Credentials, emails and mobile numbers in its cluster store (etcd) were exposed. It serves over 100 universities, but no university data leak is confirmed. [Reported]
- 12.31: Whether the Gyeonggi disability income app breach (INC-2026-1231-GYEONGGI-NURIM), which ran on NAVER Cloud, is linked is being checked. [Reported]

## 2. Attack Techniques

- The attacker entered NKS with customer API keys and took settings and credentials of some clusters. [Reported] ([DailySecu, Mindlogic also hit by the NAVER Cloud breach (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210558))
- How the API keys leaked is undisclosed. On 12.25 the company said the path and scale were under investigation. [Reported] ([ZDNet Korea, NAVER Cloud leaks administrator contacts, emergency steps for all customers (2026.12.25)](https://zdnet.co.kr/view/?no=20261225210458))
- Cutting every customer's temporary keys suggests it also wanted to rule out abuse of keys or tokens. [Inferred] ([ZDNet Korea, NAVER Cloud leaks administrator contacts, emergency steps for all customers (2026.12.25)](https://zdnet.co.kr/view/?no=20261225210458))
- Where we looked: ZDNet Korea, DigitalToday, Hankyung, Asia Economy, SEN TV, Boannews, DailySecu. Only the title of the public cloud notice could be read.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Agencies on NKS should reissue cluster administrator certificates and access keys.
- **Access logs:** Review sub account creation, key issuance and cluster logins around 12.22.
- **Temporary keys:** Apps that cache STS keys need new keys and a restart.

## References

- ZDNet Korea, NAVER Cloud leaks administrator contacts, emergency steps for all customers (2026.12.25): https://zdnet.co.kr/view/?no=20261225210458
- Hankyung, NAVER Cloud also breached after NHN (2026.12.25): https://www.hankyung.com/article/2026122525627
- Asia Economy, NAVER Cloud public agency service hacked (2026.12.25): https://view.asiae.co.kr/article/2026122520032455661
- DigitalToday, NAVER Cloud emergency security steps (2026.12.25): https://www.digitaltoday.co.kr/news/articleView.html?idxno=725483
- SEN TV, NAVER Cloud leaks some customer administrator data (2026.12.25): https://www.sentv.co.kr/article/view/sentv202612250020
- Boannews, NAVER Cloud public agency service hacked (2026.12.25): https://www.boannews.com/news/articleView.html?idxno=148245
- DailySecu, NAVER Cloud cyber breach (2026.12.25): https://www.dailysecu.com/news/articleView.html?idxno=210496
- DailySecu, Mindlogic also hit by the NAVER Cloud breach (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210558

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
