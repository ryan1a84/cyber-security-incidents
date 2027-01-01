# [Incident Record] SEGA Fave (세가 페이브) (ALL.Net/Aime, Japan)

> Summary: Outage of more than two weeks, extending to other companies' arcade games. Breach of a shared network server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1102-SEGA-FAVE-ALLNET |
| Target | SEGA Fave (ALL.Net/Aime, Japan) |
| Category | Overseas Game Company |
| Occurred | 11.1 |
| Disclosed | 11.2 |
| Type | - |
| Damage | Outage of more than two weeks, extending to other companies' arcade games |
| Cause | Breach of a shared network server |
| Impact Scale | - |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Single point of failure in a shared platform: a single breach of SEGA Fave's ALL.Net/Aime servers halted online features for more than two weeks not only for SEGA but also for other companies' arcade titles such as Bandai Namco's Taiko no Tatsujin [Official].

## 2. Attack Techniques

- At 15:00 on November 1, all ALL.Net/Aime-related services were suspended. [Official] ([SEGA Fave, Apology and notice regarding unauthorized access, 1st report (2026.11.2)](https://www.segafave.co.jp/news/261102_1))
- The compromised server held no payment or card information, and the initial investigation did not confirm any customer data leak. [Official] ([SEGA Fave, Apology and notice regarding unauthorized access, 1st report (2026.11.2)](https://www.segafave.co.jp/news/261102_1))
- As of mid-December, only the first report had been issued, and the cause and path were not disclosed. [Official] ([SEGA Fave, Apology and notice regarding unauthorized access, 1st report (2026.11.2)](https://www.segafave.co.jp/news/261102_1))
- A 2nd report came out on November 16 and a 3rd on the 27th, but neither described the cause or intrusion method [Official] ([SEGA, Notice regarding unauthorized access, 3rd report (2026.11.27)](https://www.sega.jp/important_infos/detail/261127_3/))
- As of November 27, the company stated it was continuing to investigate the impact of the unauthorized access [Official] ([SEGA, Notice regarding unauthorized access, 3rd report (2026.11.27)](https://www.sega.jp/important_infos/detail/261127_3/))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: SEGA Fave notice 261102_1; Game*Spark; GameBusiness.jp 11.12 and 11.15; Business+IT; CyberInsider; SmartScope

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the externally exposed services and operations accounts of the shared network server.
- **Shared platform:** Isolate by service so that other companies' titles do not stop along with it.

## References

- Game*Spark, Progress on ALL.Net/Aime unauthorized access (2026.11.15): https://gamespark.jp/article/2026/11/15/174885.html
- SEGA Fave, Apology and notice regarding unauthorized access, 1st report (2026.11.2): https://www.segafave.co.jp/news/261102_1
- SEGA, Notice regarding unauthorized access, 3rd report (2026.11.27): https://www.sega.jp/important_infos/detail/261127_3/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
