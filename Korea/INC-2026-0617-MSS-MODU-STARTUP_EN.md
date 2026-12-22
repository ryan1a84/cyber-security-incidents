# [Incident Record] Ministry of SMEs and Startups (중소벤처기업부) · Korea Institute of Startup & Entrepreneurship Development (창업진흥원) (Everyone's Startup Platform, 모두의 창업 플랫폼)

> Summary: Emails, review comments and idea summaries of 5,000 selected applicants. API responses included non-public data and the decryption key; collected by crawling.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0617-MSS-MODU-STARTUP |
| Target | Ministry of SMEs and Startups · Korea Institute of Startup & Entrepreneurship Development (Everyone's Startup Platform) |
| Category | Domestic |
| Occurred | 6.15 |
| Disclosed | 6.17 |
| Type | API vulnerability (unauthorized collection) |
| Damage | Emails, review comments and idea summaries of 5,000 selected applicants |
| Cause | API responses included non-public data and the decryption key; collected by crawling |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 6.15: After the profiles of 5,000 selected applicants were published (9 a.m.), there were attempts to access non-public data; the operator learned of it around 3 p.m. through user inquiries and blocked the unauthorized access path at 4 p.m. [Official]
- 6.17: First report that the emails, idea summaries and review comments of about 5,000 selected applicants had been viewed without authorization. [Reported]
- 6.18: The Ministry of SMEs and Startups announced notification of affected people, a public notice, a report to KISA and the opening of a damage report center. It said 9 IPs had accessed the data at the time and that the leaked personal information was limited to email addresses. [Official]
- 6.21: A selected applicant said on social media that they had reported a similar vulnerability on 5.7 (exposure of about 16,000 idea list entries and about 20,000 team member records). [Reported]
- 7.31: A joint investigation with the National Intelligence Service found that some APIs contained non-public data together with the decryption key, which was extracted by crawling; the number of accessing IPs was corrected to 39 domestic IPs. Police are investigating. [Reported]

## 2. Attack Techniques

- On 6.15 an AI solutions company obtained non-public email addresses through abnormal API calls and sent promotional emails to the selected applicants (according to the Korea Institute of Startup & Entrepreneurship Development's incident report). [Reported] ([Newsis (뉴시스), 'Everyone's Startup' data leak turns out… "risk warned a month earlier" (2026.6.21)](https://www.newsis.com/view/NISX20260621_0003677295))
- The email addresses were not shown on screen, but security on some server APIs such as applicant profiles and review comments was lax, so they could be taken through API calls, automated collection and app crawling. [Reported] ([Newsis, 'Everyone's Startup' data leak turns out… "risk warned a month earlier" (2026.6.21)](https://www.newsis.com/view/NISX20260621_0003677295))
- The non-public data was encrypted, but the encryption key that could decrypt it was also leaked through the API. [Reported] ([Money Today (머니투데이), "Even the encryption key leaked through the API": MSS apologizes and announces prevention measures for 'Everyone's Startup' (2026.7.31)](https://www.mt.co.kr/future/2026/07/31/2026073109575760807))
- 39 domestic IPs attempted to access the non-public data; police are investigating the link between the collectors and the AI solutions company. [Reported] ([Newsis, 'Data leak' Everyone's Startup strengthens security… "2nd cohort starts in August" (Roundup) (2026.7.31)](https://newsis.com/view/NISX20260731_0003731539))

## 3. Prevention Checkpoints

- **API responses:** Remove non-public fields not used on screen and decryption keys from responses, and verify field- and object-level permissions on the server.
- **Collection detection:** Log every API call and detect and block surges in call volume per IP/account (crawling) in real time. Reproduce and act on external vulnerability reports immediately.
- **Disclosure scope:** Require login even to view public profiles, and check which fields the API exposes before publishing information.

## References

- Ministry of SMEs and Startups (Policy Briefing), Prompt blocking measures completed for the 'Everyone's Startup' personal information leak (2026.6.18): https://www.korea.kr/news/policyNewsView.do?newsId=148966754
- Herald Economy (헤럴드경제), 'Everyone's Startup' selected applicants' personal information leaked… "idea summaries were stolen too" (2026.6.17): https://www.heraldk.com/article/2026061721193877079
- Newsis, "Apology for leak of 5,000 people's data"… 'Everyone's Startup' in crisis (Roundup) (2026.6.18): https://www.newsis.com/view/NISX20260618_0003674995
- Newsis, 'Everyone's Startup' data leak turns out… "risk warned a month earlier" (2026.6.21): https://www.newsis.com/view/NISX20260621_0003677295
- Money Today, "Even the encryption key leaked through the API": MSS apologizes and announces prevention measures for 'Everyone's Startup' (2026.7.31): https://www.mt.co.kr/future/2026/07/31/2026073109575760807
- Newsis, 'Data leak' Everyone's Startup strengthens security… "2nd cohort starts in August" (Roundup) (2026.7.31): https://newsis.com/view/NISX20260731_0003731539

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
