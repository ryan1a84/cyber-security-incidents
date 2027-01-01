# [Incident Record] Lotte ON (롯데온)

> Summary: About 7.14 million people, including building entrance door codes. Illegal logins through abnormal calls; details undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-LOTTE-ON |
| Target | Lotte ON |
| Category | Domestic |
| Occurred | 12.5 |
| Disclosed | 12.10 |
| Type | Abnormal system calls |
| Damage | About 7.14 million people, including building entrance door codes |
| Cause | Illegal logins through abnormal calls; details undisclosed |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- An outsider logged in illegally through 'abnormal system calls' [Official]
- Illegal login occurred at around 10 a.m. on December 5, noticed around December 7, announced December 10 [Reported]
- Building entrance door codes and refund accounts were stored together with member information, which enlarged the damage [Inferred].

## 2. Attack Techniques

- The illegal login was at around 10 a.m. on Saturday, December 5, and detection was on Monday, December 7. [Reported] ([Herald Economy (헤럴드경제), Lotte On suffers data breach affecting 7.14M (2026.12.10)](https://biz.heraldcorp.com/article/10965811))
- After detection, the company blocked the attacking IPs and access paths. [Official] ([Yonhap News (연합뉴스), Personal data of 7.14 million Lotte ON members leaked (2026.12.10)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1452369))
- Due to technical limitations it could not identify the leaked items per customer, so it notified all possible items. [Official] ([Herald Economy, Lotte On suffers data breach affecting 7.14M (2026.12.10)](https://biz.heraldcorp.com/article/10965811))
- Of the 7.14 million leaked, 3.36 million had only their connecting information (CI) leaked. [Official] ([Weekly Kyunghyang (주간경향), CI of 3.36 million Lotte ON users leaked (2026.12.13)](https://weekly.khan.co.kr/article/202612132228001))
- Lotte ON did not answer specific questions such as whether CI was encrypted. [Reported] ([Weekly Kyunghyang, CI of 3.36 million Lotte ON users leaked (2026.12.13)](https://weekly.khan.co.kr/article/202612132228001))
- Deep-dive analysis: [deep/INC-2026-1210-LOTTE-ON_DEEP_EN.md](../../deep/2026/INC-2026-1210-LOTTE-ON_DEEP_EN.md)

## 3. Prevention Checkpoints

- **Login API:** Check for bypass paths that let a login pass through abnormal calls. (based on inferred path)
- **Weekend monitoring:** Alert on abnormal login calls in real time, including on weekends.
- **Building entrance door codes:** Delete building entrance door codes for orders whose delivery is complete.
- Recommendations by Development/Operations/Management: [Deep-dive analysis Chapter 6](../../deep/2026/INC-2026-1210-LOTTE-ON_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Financial News (파이낸셜뉴스), Lotte ON leaks 7.14 million (2026.12.10): https://www.fnnews.com/news/202612101624190637
- Herald Economy, Lotte On suffers data breach affecting 7.14M (2026.12.10): https://biz.heraldcorp.com/article/10965811
- Yonhap News, Personal data of 7.14 million Lotte ON members leaked (2026.12.10): https://www.koreancenter.or.kr/news/articleView.html?idxno=1452369
- Weekly Kyunghyang, CI of 3.36 million Lotte ON users leaked (2026.12.13): https://weekly.khan.co.kr/article/202612132228001

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
