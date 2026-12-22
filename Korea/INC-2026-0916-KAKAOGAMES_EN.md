# [Incident Record] Kakao Games (카카오게임즈) (Partners, RINK)

> Summary: 243 people (140 initially, 103 more), service identification codes and linked IDs. Abnormal access exploiting a vulnerability in the Partners and RINK systems; vulnerability type undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0916-KAKAOGAMES |
| Target | Kakao Games (Partners, RINK) |
| Category | Domestic Game |
| Occurred | 9.12~9.13 |
| Disclosed | 9.16 |
| Type | - |
| Damage | 243 people (140 initially, 103 more), service identification codes and linked IDs |
| Cause | Abnormal access exploiting a vulnerability in the Partners and RINK systems; vulnerability type undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abnormal access exploiting a vulnerability in the Partners and RINK systems; vulnerability type undisclosed
- Attack from 9.12 22:44 to 9.13 19:37; leak confirmed by log analysis at 9.14 00:50 [Official]
- Notice on 9.16 (140 people); after further confirmation on 9.20, notice of 103 more on 9.21 [Official]
- Access path and accounts blocked, reported to the PIPC, external security firm investigating the cause [Official]

## 2. Attack Techniques

- RINK is a streaming service that lets users remotely control a game running on a PC from a smartphone app. [Reported] ([Money Today (머니투데이), Kakao Games leaks personal data of 140 people (2026.9.17)](https://supple.kr/news/cmu4rb2y50025ifc98bj3vz8w))
- Partners is a program for creating game promotional content with creators and users. [Reported] ([Money Today, Kakao Games leaks personal data of 140 people (2026.9.17)](https://supple.kr/news/cmu4rb2y50025ifc98bj3vz8w))
- The leak was found about 26 hours later through after-the-fact log analysis, not real-time anomaly detection. [Reported] ([The Elec (디일렉), Kakao Games leaks data of 140 people (2026.9.19)](https://www.thelec.kr/news/articleView.html?idxno=62513))
- Response measures included vulnerability checks and patching, blocking related accounts, and preserving logs and evidence. [Official] ([The Elec, Kakao Games leaks data of 140 people (2026.9.19)](https://www.thelec.kr/news/articleView.html?idxno=62513))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the Partners and RINK web functions that return linked IDs.
- **Real-time detection:** Watch Partners and RINK access logs with real-time alerts instead of after-the-fact analysis.

## References

- Kakao Games, Notice of personal data leak and preventive measures (2026.9.16): https://bbs-pub.kakaogames.com/gaia/do/notice/read?articleId=745&bbsId=GMN001&pageIndex=1
- SBS Biz, Kakao Games personal data leak grows to 243 people (2026.9.22): https://biz.sbs.co.kr/amp/article/20000336313
- The Elec, Kakao Games leaks data of 140 people… aware only 26 hours after the attack (2026.9.19): https://www.thelec.kr/news/articleView.html?idxno=62513
- Money Today, Kakao Games leaks personal data of 140 people (2026.9.17): https://supple.kr/news/cmu4rb2y50025ifc98bj3vz8w

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
