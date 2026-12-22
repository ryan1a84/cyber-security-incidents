# [Incident Record] Pulmuone (풀무원) (Shop Pulmuone)

> Summary: About 570,000 people (69% dormant), including building entrance passwords. Member information lookup; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1212-PULMUONE |
| Target | Pulmuone (풀무원) (Shop Pulmuone) |
| Category | Domestic |
| Occurred | 12.9 |
| Disclosed | 12.12 |
| Type | Unauthorized access |
| Damage | About 570,000 people (69% dormant), including building entrance passwords |
| Cause | Member information lookup; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Online mall member information lookup; path undisclosed [Official].
- About 69% of the 570,000 leaked were dormant members. Even if stored separately, they appear to have been within the attacker's reach [Inferred].
- As at Lotte ON, building entrance passwords were stored together with member information [Official].

## 2. Attack Techniques

- Around 8:32 p.m. on December 9, member information was looked up without authorization via external system access. [Reported] ([SBS Biz, Pulmuone breached too…personal data of 570,000 customers leaked (2026.12.12)](https://biz.sbs.co.kr/amp/article/20000352378))
- The company described the intrusion path only as an 'illegal route' and did not disclose the specific path. [Reported] ([Wikitree (위키트리), Shop Pulmuone leaks data of 570,000…building entrance passwords leaked too (2026.12.12)](https://www.wikitree.co.kr/articles/1182732))
- After blocking the intrusion path and preserving evidence, it built new servers and re-reviewed access rights. [Reported] ([SBS Biz, Pulmuone breached too…personal data of 570,000 customers leaked (2026.12.12)](https://biz.sbs.co.kr/amp/article/20000352378))
- TV Chosun reported that 5,800 building entrance passwords leaked. [Reported] ([Wikitree, Shop Pulmuone leaks data of 570,000…building entrance passwords leaked too (2026.12.12)](https://www.wikitree.co.kr/articles/1182732))

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review external systems and admin access paths that reach the online mall member DB.
- **Building entrance passwords:** Delete building entrance passwords for orders whose delivery is complete.

## References

- Dailysecu (데일리시큐), Pulmuone leak of 570,000 people (2026.12.13): https://www.dailysecu.com/news/articleView.html?idxno=210207
- SBS Biz, Pulmuone breached too…personal data of 570,000 customers leaked (2026.12.12): https://biz.sbs.co.kr/amp/article/20000352378
- Wikitree, Shop Pulmuone leaks data of 570,000…building entrance passwords leaked too (2026.12.12): https://www.wikitree.co.kr/articles/1182732

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
