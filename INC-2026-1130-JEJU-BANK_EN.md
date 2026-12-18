# [Incident Record] Jeju Bank (제주은행)

> Summary: About 28 people (corporate customers and vendor/partner employees), security pledge documents. Unauthorized access to the digital document box and corporate non-face-to-face sign-up system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1130-JEJU-BANK |
| Target | Jeju Bank |
| Category | Domestic |
| Occurred | 11.28–11.29 |
| Disclosed | 11.30 |
| Type | Web service intrusion |
| Damage | About 28 people (corporate customers and vendor/partner employees), security pledge documents |
| Cause | Unauthorized access to the digital document box and corporate non-face-to-face sign-up system |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Unauthorized access to the digital document box and corporate non-face-to-face sign-up system
- Mid-November attack on the digital document box, security pledges of 27 people leaked [Reported]
- 11.28–29 attack on the corporate non-face-to-face sign-up system, leak of 1 customer confirmed [Reported]
- 12.7 FSS emergency inspection team began on-site inspection [Reported]

## 2. Attack Techniques

- The November attacks are believed to have used an AI agent and occurred twice, two weeks apart. [Inferred] ([SBS Biz, FSS begins on-site inspection of Jeju Bank hacking incident (2026.12.8)](https://biz.sbs.co.kr/amp/article/20000351550))
- The FSS emergency inspection team TF is reviewing the entire security system and identifying vulnerabilities. [Reported] ([SBS Biz, FSS begins on-site inspection of Jeju Bank hacking incident (2026.12.8)](https://biz.sbs.co.kr/amp/article/20000351550))

## 3. Prevention Checkpoints

- **Digital document box:** Check on the server that a document box file request belongs to the corporate customer making it. (based on inferred path)
- **Non-face-to-face sign-up:** Apply the same authorization checks to the corporate non-face-to-face sign-up system. (based on inferred path)
- **Prepare for repeat attacks:** After a first attack, immediately check other external-facing systems against the same standard.

## References

- Money Today (머니투데이), After Shinhan Financial's Shinhan Bank and Vietnam subsidiary, Jeju Bank also hacked (2026.11.30): https://www.mt.co.kr/finance/2026/11/30/2026113016401080158
- Seoul Economic Daily (서울경제), FSS inspects Jeju Bank on site over data leak (2026.12.8): https://m.sedaily.com/article/20124212
- SBS Biz, FSS begins on-site inspection of Jeju Bank hacking incident (2026.12.8): https://biz.sbs.co.kr/amp/article/20000351550

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
