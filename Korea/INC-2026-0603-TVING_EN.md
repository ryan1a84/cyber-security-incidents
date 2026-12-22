# [Incident Record] TVING (티빙)

> Summary: 39.54 million accounts (incl. duplicates), 20 items including CI and refund account. DB connection info stolen using production access keys stored in plaintext in source code.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0603-TVING |
| Target | TVING |
| Category | Domestic |
| Occurred | 5.29~5.31 |
| Disclosed | 6.3 |
| Type | Development environment access key theft |
| Damage | 39.54 million accounts (incl. duplicates), 20 items including CI and refund account |
| Cause | DB connection info stolen using production access keys stored in plaintext in source code |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- DB connection info stolen using production access keys stored in plaintext in source code
- 5.29 intrusion into the development environment with a stolen key; 361 projects leaked [Official]
- 5.31 re-intrusion with another key; 24GB of user data exfiltrated overseas [Official]
- Encryption keys leaked as well; KISA report delayed by 29 hours [Official]

## 2. Attack Techniques

- The leaked projects contained 43 production access keys hardcoded in plaintext, of which the attacker used 2. [Official] ([Korea Policy Briefing (정책브리핑), TVING public-private joint investigation team results (2026.9.4)](https://www.korea.kr/news/policyNewsView.do?newsId=156780195))
- During the first exfiltration a tool was planted in cloud storage, but the job was blocked by a CPU 100% alert. [Official] ([Korea Policy Briefing, TVING public-private joint investigation team results (2026.9.4)](https://www.korea.kr/news/policyNewsView.do?newsId=156780195))
- The second time, a virtual server was created with another key, data bulk-copied, sent to an overseas account, and the server deleted. [Official] ([Korea Policy Briefing, TVING public-private joint investigation team results (2026.9.4)](https://www.korea.kr/news/policyNewsView.do?newsId=156780195))
- The second exfiltration kept CPU usage under 10% to evade CPU-based alerts. [Official] ([Korea Policy Briefing, TVING public-private joint investigation team results (2026.9.4)](https://www.korea.kr/news/policyNewsView.do?newsId=156780195))
- TVING treated the first CPU spike as simple overload and took no further action, allowing re-intrusion. [Reported] ([Digital Daily (디지털데일리), [Q&A] Government: "TVING did not recognize first attack as hacking" (2026.9.3)](https://www.ddaily.co.kr/page/view/2026090315401333154))
- The initial key theft path could not be identified because log retention periods had expired, and keys flagged in a 2024 penetration test were also left in place. [Official] ([Korea Policy Briefing, TVING public-private joint investigation team results (2026.9.4)](https://www.korea.kr/news/policyNewsView.do?newsId=156780195))

## 3. Prevention Checkpoints

- **Production access keys:** Immediately revoke hardcoded keys found in source code and penetration tests.
- **Cloud alerts:** Besides CPU alerts, also detect virtual server creation and bulk transfers.
- **Encryption keys:** Store encryption keys separately, under different permissions from the personal data DB.

## References

- Korea Policy Briefing, TVING public-private joint investigation team results (2026.9.4): https://www.korea.kr/news/policyNewsView.do?newsId=156780195
- Digital Daily, TVING personal data leaked in hack by unidentified actor (2026.6.3): https://www.ddaily.co.kr/page/view/2026060314024371462
- Digital Daily, Up to 13 accounts per person… account data of all TVING subscribers stolen (2026.9.3): https://www.ddaily.co.kr/page/view/2026090316103439640
- SBS Biz, TVING's 39.54 million accounts drained… 'developer keys' stolen (2026.9.3): https://biz.sbs.co.kr/amp/article/20000332655
- Digital Daily, [Q&A] Government: "TVING did not recognize first attack as hacking" (2026.9.3): https://www.ddaily.co.kr/page/view/2026090315401333154

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
