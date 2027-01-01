# [Incident Record] Korea Post (우정사업본부) (Internet Post Office)

> Summary: About 730,000 people. Abuse of lookups in the non-member delivery location change service.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1127-EPOST |
| Target | Korea Post (우정사업본부) (Internet Post Office) |
| Category | Domestic |
| Occurred | 11.17 |
| Disclosed | 11.27 |
| Type | Web service intrusion |
| Damage | About 730,000 people |
| Cause | Abuse of lookups in the non-member delivery location change service |
| Impact Scale | Large |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Intrusion path: the attacker accessed, from overseas IPs, a non-member function that lets people who received a delivery notice text change the delivery location [Official/Reported].
- November 17–24: recipient information for registered mail in delivery was looked up over 8 days.
- November 25: detected
- November 27: disclosed (first report); figures announced November 28 [Reported]
- Weakness: whether it was authentication bypass or sequential number enumeration was not disclosed. Judging from the follow-up measures (blocking overseas IPs, suspending non-member services), there appear to have been no access controls or lookup limits on the non-member function [Inferred].

## 2. Detailed Analysis (3.4 Hyundai Card and Internet Post Office (bulk collection via unauthenticated lookup functions))

- The pattern was mass calls to lookup functions usable without login. Hyundai Card saw bypass-proxy IPs and the Internet Post Office saw overseas IPs; whether IPs were rotated was not confirmed. Since the function itself behaves normally, WAF signatures do not catch it; volume- and pattern-based detection and minimizing response data are needed.

## 3. Attack Techniques

- The target was the recipient delivery location change function of the mobile Internet Post Office. [Reported] ([Money Today Broadcasting (머니투데이방송), Post office personal data leak grows to 730,000 (2026.11.30)](https://news.mtn.co.kr/article/2026113020363659809))
- Signs of the leak were detected around 10:30 on November 25. [Official] ([Special Times (스페셜타임스), Internet Post Office leak of 730,000 people (2026.11.30)](https://www.specialtimes.co.kr/news/articleView.html?idxno=492223))
- The non-member login service was suspended temporarily along with that service. [Official] ([Segye Ilbo (세계일보), Helpless against public, financial and telecom hacking (2026.11.30)](https://www.segye.com/newsView/20261130519376))
- It said the security vulnerability was fixed through an emergency inspection by the Ministry of Science and ICT (MSIT). [Official] ([Yonhap News (연합뉴스) (posted by Korean Center), Korea Post completes leak notification, strengthens checks (2026.12)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1447795))
- The government decided to fully rebuild the Internet Post Office. [Official] ([Yonhap News (posted by Korean Center), Korea Post completes leak notification, strengthens checks (2026.12)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1447795))
- Deep analysis: [deep/INC-2026-1127-EPOST_DEEP_EN.md](../../deep/2026/INC-2026-1127-EPOST_DEEP_EN.md)

## 4. Prevention Checkpoints

- **Delivery location change:** Require recipient verification and per-IP lookup limits for non-member lookups. (based on inferred path)
- **Registered mail lookup volume:** Detect bulk lookups of recipient information from overseas IPs the same day.
- **Lookup responses:** Return only the recipient information strictly needed on the delivery location change screen.
- Recommendations by Development/Operations/Management: [Deep analysis chapter 6](../../deep/2026/INC-2026-1127-EPOST_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Yonhap News (posted by Korean Center), Internet Post Office leak (2026.11.30): https://www.koreancenter.or.kr/news/articleView.html?idxno=1447229
- Byline Network (바이라인네트워크), Internet Post Office delivery location change service (2026.11.29): https://byline.network/2026/11/29-583/
- Money Today Broadcasting, Post office personal data leak grows to 730,000 (2026.11.30): https://news.mtn.co.kr/article/2026113020363659809
- Special Times, Internet Post Office leak of 730,000 people (2026.11.30): https://www.specialtimes.co.kr/news/articleView.html?idxno=492223
- Segye Ilbo, Helpless against public, financial and telecom hacking (2026.11.30): https://www.segye.com/newsView/20261130519376
- Yonhap News (posted by Korean Center), Korea Post completes leak notification, strengthens checks (2026.12): https://www.koreancenter.or.kr/news/articleView.html?idxno=1447795

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
