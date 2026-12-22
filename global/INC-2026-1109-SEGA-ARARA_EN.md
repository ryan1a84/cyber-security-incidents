# [Incident Record] SEGA (세가) / SEGA Fave (세가 페이브) (Japan)

> Summary: About 2.2 million email addresses. Breach of the email-sending outsourced processor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1109-SEGA-ARARA |
| Target | SEGA / SEGA Fave (Japan) |
| Category | Overseas Game Company |
| Occurred | 11.9 |
| Disclosed | 11.9 |
| Type | - |
| Damage | About 2.2 million email addresses |
| Cause | Breach of the email-sending outsourced processor |
| Impact Scale | - |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- SEGA: email sender Arara (아라라)
- Single point of failure in a shared platform: one breach of SEGA Fave's ALL.Net/Aime servers halted online functions for more than two weeks not only for SEGA but also for other companies' arcade titles such as Bandai Namco's Taiko no Tatsujin [Official].

## 2. Attack Techniques

- SQL injection (SQLi) in the Arara message service server was the root cause. [Reported] ([atsoho, Arara message unauthorized access summary (reflecting 12.4 report) (2026.12)](https://atsoho.com/blog/arara-message-unauthorized-access))
- Using server access info obtained via SQLi, the attacker connected to 97 client servers and extracted DBs. [Reported] ([atsoho, Arara message unauthorized access summary (reflecting 12.4 report) (2026.12)](https://atsoho.com/blog/arara-message-unauthorized-access))
- Legitimate credentials were used to pass existing defenses, and response after SQLi detection was slow. [Reported] ([atsoho, Arara message unauthorized access summary (reflecting 12.4 report) (2026.12)](https://atsoho.com/blog/arara-message-unauthorized-access))
- In the shared environment, data was taken via the export function after logging into the admin console. [Reported] ([atsoho, Arara message unauthorized access summary (reflecting 12.4 report) (2026.12)](https://atsoho.com/blog/arara-message-unauthorized-access))
- From October 28~30, the service environment was abused to send up to 7.13 million phishing emails impersonating card companies. [Reported] ([Business+IT (비즈니스+IT), Arara message second report (2026.11)](https://www.sbbit.jp/article/cont1/188012))
- The SEGA case is separate from the ALL.Net/Aime breach. [Reported] ([GameBusiness.jp, SEGA email outsourced processor leaks 2.19 million records (2026.11.9)](https://www.gamebusiness.jp/article/2026/11/09/28599.html))

## 3. Prevention Checkpoints

- **Sending outsourced processor:** Require SQL injection test results for the message service as a condition of outsourcing.
- **DB connection info:** Do not leave our DB connection info in plaintext on the outsourced processor's servers.
- **Export function:** Detect bulk exports from the admin console and alert immediately.

## References

- GAME Watch, SEGA outsourced processor unauthorized access (2026.11.9): https://game.watch.impress.co.jp/docs/news/2154846.html
- atsoho, Arara message unauthorized access summary (reflecting 12.4 report) (2026.12): https://atsoho.com/blog/arara-message-unauthorized-access
- Business+IT, Arara message second report (2026.11): https://www.sbbit.jp/article/cont1/188012
- GameBusiness.jp, SEGA email outsourced processor leaks 2.19 million records (2026.11.9): https://www.gamebusiness.jp/article/2026/11/09/28599.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
