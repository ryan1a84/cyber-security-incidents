# [Incident Record] NAVER Cloud (네이버클라우드) (NKS Kubernetes service for public agencies)

> Summary: Email and phone number of some customer administrators; scale undisclosed. Outside attacker accessed NKS; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1225-NAVER-CLOUD-GOV-NKS |
| Target | NAVER Cloud (네이버클라우드) (NKS Kubernetes service for public agencies) |
| Category | Domestic |
| Occurred | 12.22~12.23 (noticed) |
| Disclosed | 12.25 |
| Type | Unauthorized access |
| Damage | Email and phone number of some customer administrators; scale undisclosed |
| Cause | Outside attacker accessed NKS; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-26 |

## 1. Incident Overview

- Abnormal access by an outside attacker was found in NKS for public agencies. Reports differ on the detection date: 12.22 (ZDNet Korea, SEN TV) or 12.23 (Hankyung, Asia Economy). [Reported]
- Outside access was blocked and administrator credentials were destroyed. The PIPC and KISA were told. [Reported]
- 12.25: Temporary keys (STS) of all customers, private and financial included, were disabled and reissue was announced. [Reported]
- Issuing access keys, creating or editing sub accounts and resetting passwords through outside programs were also paused. [Reported]
- The company said users of the agencies' public services were not affected. No link to the December NHN Cloud breach has been confirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. The company said the path and scale are under investigation. [Reported] ([ZDNet Korea, NAVER Cloud leaks administrator contacts, emergency steps for all customers (2026.12.25)](https://zdnet.co.kr/view/?no=20261225210458))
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

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
