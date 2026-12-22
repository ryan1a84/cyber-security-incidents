# [Incident Record] Gmarket (G마켓)

> Summary: Unauthorized use of e-coupon PINs. External service API vulnerability.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1028-GMARKET |
| Target | Gmarket |
| Category | Domestic |
| Occurred | 10.28 |
| Disclosed | 10.28 |
| Type | Web/API |
| Damage | Unauthorized use of e-coupon PINs |
| Cause | External service API vulnerability |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- The company described it as 'unauthorized access exploiting an external service API vulnerability' [Official].
- October 28, 09:36 – 29, 17:38 (about 32 hours): Names, e-coupon PINs and contact details were looked up, then the PINs were registered under third parties' names and used [Official].
- October 30: Detected from signs of PINs used without customer consent [Official].

## 2. Attack Techniques

- Unauthorized access was made to Gmarket's internal service via an external service API. [Reported] ([Insight (인사이트), Unauthorized use of Gmarket e-coupons (2026.11.4)](https://www.insight.co.kr/news/580270))
- It said login passwords were not leaked. [Official] ([Insight, Unauthorized use of Gmarket e-coupons (2026.11.4)](https://www.insight.co.kr/news/580270))
- IDs, emails and addresses were also looked up along with the PINs. [Official] ([Insight, Unauthorized use of Gmarket e-coupons (2026.11.4)](https://www.insight.co.kr/news/580270))
- On November 1 it reported to the PIPC and replaced customers' held e-coupon PINs in sequence. [Official] ([Insight, Unauthorized use of Gmarket e-coupons (2026.11.4)](https://www.insight.co.kr/news/580270))
- On October 29 a post appeared in an online community saying Cultureland gift certificates had been used without authorization. [Claimed] ([Saturday Economy (토요경제), Signs of unauthorized use of Gmarket e-coupon PINs (2026.10)](https://sateconomy.co.kr/news/view/1065616548811651))

## 3. Prevention Checkpoints

- **External integration API:** Prevent others' e-coupon PINs from being looked up via external service APIs.
- **PIN registration:** Detect patterns of e-coupon PINs being registered to accounts under a different name.

## References

- Byline Network (바이라인네트워크), Unauthorized use of Gmarket e-coupons (2026.10.30): https://byline.network/2026/10/30_12982737/
- News Tomato (뉴스토마토), Gmarket API vulnerability (2026.11.2): https://newstomato.com/ReadNews.aspx?no=1318867
- Insight, Unauthorized use of Gmarket e-coupons (2026.11.4): https://www.insight.co.kr/news/580270
- Saturday Economy, Signs of unauthorized use of Gmarket e-coupon PINs (2026.10): https://sateconomy.co.kr/news/view/1065616548811651

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
