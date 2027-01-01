# [Incident Record] SOOP (SOOP Store, 숲토어)

> Summary: 668 people. SQL injection in the partner management function.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-SOOP |
| Target | SOOP (SOOP Store) |
| Category | Domestic Game |
| Occurred | 12.6 |
| Disclosed | 12.9 |
| Type | - |
| Damage | 668 people |
| Cause | SQL injection in the partner management function |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Intrusion path: The attacker accessed the DB through SQL injection in the partner (B2B) management function, not the regular member pages [Official].
- Damage: Authentication tokens for external service integrations were also queried, but they had expired or were invalidated the same day [Official].
- Detection: Detected and patched on December 6 through in-house monitoring; announced on December 9.

## 2. Attack Techniques

- The attack began around 08:00 on December 6, and the actual leak was confirmed around 15:00. [Official] ([CEO Score Daily (CEO스코어데일리), Security vulnerability in SOOP Store partner management function exploited (2026.12.9)](https://www.ceoscoredaily.com/page/view/2026120916334846688))
- Reported to KISA around 00:24 on December 7. [Official] ([CEO Score Daily, Security vulnerability in SOOP Store partner management function exploited (2026.12.9)](https://www.ceoscoredaily.com/page/view/2026120916334846688))
- Both access and refresh tokens for external service integrations were queried. [Official] ([Money Today Broadcasting (머니투데이방송), [Exclusive] SOOP hacked… member personal information and authentication tokens leaked (2026.12.9)](https://news.mtn.co.kr/article/2026120912222223121))
- The secret key used for partner app authentication was rotated. [Official] ([Money Today Broadcasting, [Exclusive] SOOP hacked… member personal information and authentication tokens leaked (2026.12.9)](https://news.mtn.co.kr/article/2026120912222223121))
- Even records of account migration from global to Korean SOOP were extracted from the DB. [Official] ([Money Today Broadcasting, [Exclusive] SOOP hacked… member personal information and authentication tokens leaked (2026.12.9)](https://news.mtn.co.kr/article/2026120912222223121))
- The scope of the leak and the affected people were identified by analyzing web access logs. [Official] ([CEO Score Daily, Security vulnerability in SOOP Store partner management function exploited (2026.12.9)](https://www.ceoscoredaily.com/page/view/2026120916334846688))
- Deep analysis: [deep/INC-2026-1209-SOOP_DEEP_EN.md](../../deep/2026/INC-2026-1209-SOOP_DEEP_EN.md)

## 3. Prevention Checkpoints

- **Partner management function:** Change the partner (B2B) management function's queries to use parameter binding.
- **Integration tokens:** Store external integration access and refresh tokens encrypted.
- Recommendations by Development/Operations/Management: [Deep analysis, Chapter 6](../../deep/2026/INC-2026-1209-SOOP_DEEP_EN.md#6-detection-and-prevention-recommendations)

## References

- Special Times (스페셜타임스), SOOP Store SQL injection: https://www.specialtimes.co.kr/news/articleView.html?idxno=496215
- CEO Score Daily, Security vulnerability in SOOP Store partner management function exploited (2026.12.9): https://www.ceoscoredaily.com/page/view/2026120916334846688
- Money Today Broadcasting, [Exclusive] SOOP hacked… member personal information and authentication tokens leaked (2026.12.9): https://news.mtn.co.kr/article/2026120912222223121

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
