# [Incident Record] Daishin Securities (대신증권)

> Summary: 38,490 people. Customer information API on the account-opening integration server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1017-DAISHIN-SECURITIES |
| Target | Daishin Securities |
| Category | Domestic |
| Occurred | 10.17 |
| Disclosed | 10.17 |
| Type | Integration server |
| Damage | 38,490 people |
| Cause | Customer information API on the account-opening integration server |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- In report section 3.8 this is grouped under the 'Daishin Securities, Samsung Securities, Korea Exchange' entry. None of the three disclosed the vulnerability type.
- Daishin Securities: The customer information API on the integration server for non-face-to-face discretionary investment account opening was accessed; the company analyzed about 60,000 requests disguised as legitimate over ten days to determine the scope [Official].

## 2. Attack Techniques

- Immediately after detection on October 17, the company blocked both the attacking IP and the bypass access IPs. [Official] ([CEO Score Daily (CEO스코어데일리), Daishin Securities detects abnormal external access and immediately blocks it (2026.10.28)](https://ceoscoredaily.com/page/view/2026102809272870938))
- Together with the Financial Security Institute, it examined all of about 60,000 signals disguised as legitimate service traffic. [Official] ([CEO Score Daily, Daishin Securities detects abnormal external access and immediately blocks it (2026.10.28)](https://ceoscoredaily.com/page/view/2026102809272870938))
- It stated that no illegal access to core business systems was found. [Official] ([CEO Score Daily, Daishin Securities detects abnormal external access and immediately blocks it (2026.10.28)](https://ceoscoredaily.com/page/view/2026102809272870938))
- As prevention measures, it announced vulnerability checks of external integration systems and stronger anomaly detection and blocking. [Official] ([CEO Score Daily, Daishin Securities detects abnormal external access and immediately blocks it (2026.10.28)](https://ceoscoredaily.com/page/view/2026102809272870938))
- As of October 29, the specific cause, method and attacker were still being identified, and the Financial Supervisory Service (FSS) was conducting an on-site inspection. [Reported] ([CBS Nocut News (CBS노컷뉴스), One year after the Lotte Card incident, the entire financial sector breached (2026.10.29)](https://nocutnews.co.kr/news/6598856))

## 3. Prevention Checkpoints

- **Integration server API:** Require caller authentication on the customer information API of the account-opening integration server.
- **Query patterns:** Group and detect customer information queries with the same pattern even when IPs change.

## References

- Byline Network (바이라인네트워크), Daishin Securities (2026.10.28): https://byline.network/2026/10/1028-5/
- CEO Score Daily, Daishin Securities detects abnormal external access and immediately blocks it (2026.10.28): https://ceoscoredaily.com/page/view/2026102809272870938
- CBS Nocut News, One year after the Lotte Card incident, the entire financial sector breached (2026.10.29): https://nocutnews.co.kr/news/6598856

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
