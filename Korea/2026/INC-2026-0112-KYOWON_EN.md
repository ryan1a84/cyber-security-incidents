# [Incident Record] Kyowon Group (교원그룹)

> Summary: About 600 virtual servers infected, 8+ services disrupted. Intrusion via an exposed server with open external ports (inferred), spread through the affiliate network.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0112-KYOWON |
| Target | Kyowon Group |
| Category | Domestic |
| Occurred | 1.10 |
| Disclosed | 1.12 |
| Type | Ransomware |
| Damage | About 600 virtual servers infected, 8+ services disrupted |
| Cause | Intrusion via an exposed server with open external ports (inferred), spread through the affiliate network |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Assets/data (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Intrusion via an internet-exposed server with open external ports, spread through the affiliate network [Reported]
- 1.10 around 8 a.m. anomaly detected; internal network isolated, reported to KISA and law enforcement that evening [Official]
- 1.12 homepage and affiliate sites disrupted; after confirming signs of external leakage, reported to the Personal Information Protection Commission (PIPC) on 1.13 [Reported]
- Investigation team estimated the leak at about 2GB, about 3% of the initially reported 80GB; whether customer data was included is not settled [Reported]

## 2. Attack Techniques

- The attacker entered through an internet-exposed server with open external ports and then moved internally. [Reported] ([Asia Economy (아시아경제), Kyowon Group's affiliates breached one after another… hacker extortion too (2026.1.12)](https://v.daum.net/v/20260112110322438))
- It spread across the whole group via the network linking the affiliates. [Reported] ([Asia Economy, Kyowon Group's affiliates breached one after another… hacker extortion too (2026.1.12)](https://v.daum.net/v/20260112110322438))
- The KISA report states there was extortion after the infection. [Reported] ([Asia Economy, Kyowon Group's affiliates breached one after another… hacker extortion too (2026.1.12)](https://v.daum.net/v/20260112110322438))
- The internal authentication/management system KSS went down and most of the network was cut off. [Reported] ([Asia Economy, Kyowon Group's affiliates breached one after another… hacker extortion too (2026.1.12)](https://v.daum.net/v/20260112110322438))
- Some logs were deleted during the attack, delaying damage assessment. [Reported] ([Byline Network (바이라인네트워크), Signs of leakage in Kyowon Group traffic analysis (2026.1.13)](https://byline.network/2026/01/13-587/))
- The 80GB figure was an error from summing per-IP cumulative values in firewall logs; reanalysis found 2GB. [Reported] ([Money Today (머니투데이), Gumon/Kyowon hacked data is 3% of first report (2026.2.8)](https://www.mt.co.kr/policy/2026/02/08/2026020516314178968))
- Reclassification (2026-12-15): Initial access path Undisclosed → Direct web/API attack (inferred), Failed control Undisclosed → Assets/data (inferred), Attack cost Unknown → Low (inferred)
- Deep analysis: [deep/INC-2026-0112-KYOWON_DEEP_EN.md](../../deep/2026/INC-2026-0112-KYOWON_DEEP_EN.md)

## 3. Prevention Checkpoints

- **Externally exposed ports:** Inventory all server ports open to the internet and close them. (based on inferred path)
- **Log retention:** Ship firewall and server logs to a separate store the attacker cannot delete.
- **Affiliate network:** Allow access between affiliate networks only on the segments that need it. (based on inferred path)
- Recommendations by Development/Operations/Management: [Deep analysis, Chapter 6](../../deep/2026/INC-2026-0112-KYOWON_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Boannews (보안뉴스), Kyowon Group hit by suspected ransomware cyberattack, services disrupted (2026.1.12): http://www.boannews.com/news/articleView.html?idxno=141438
- Boannews, Kyowon Group: 600 servers and 9.6 million people within scope of hacking incident (2026.1.14): http://www.boannews.com/news/articleView.html?idxno=141505
- Asia Economy, Kyowon Group's affiliates breached one after another… hacker extortion too (2026.1.12): https://v.daum.net/v/20260112110322438
- Byline Network, Signs of leakage in Kyowon Group traffic analysis (2026.1.13): https://byline.network/2026/01/13-587/
- Money Today, Gumon/Kyowon hacked data is 3% of first report (2026.2.8): https://www.mt.co.kr/policy/2026/02/08/2026020516314178968

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
