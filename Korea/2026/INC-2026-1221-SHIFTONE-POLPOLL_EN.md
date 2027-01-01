# [Incident Record] ShiftOne (시프트원) (political participation platform PolPoll)

> Summary: Member social login email, gender and more, some political leanings, inquiries; scale undisclosed. Admin functions called with credentials taken from an internal development server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-SHIFTONE-POLPOLL |
| Target | ShiftOne (시프트원) (political participation platform PolPoll) |
| Category | Domestic |
| Occurred | 12.18 |
| Disclosed | 12.21 |
| Type | Abuse of development server credentials |
| Damage | Member social login email, gender and more, some political leanings, inquiries; scale undisclosed |
| Cause | Admin functions called with credentials taken from an internal development server |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.18: Member and inquiry lists were viewed from 5:28 to 5:41 a.m. [Reported]
- 12.21: It was found in server logs and announced. Direct DB access was also possible, but there were no logs to tell whether it happened. [Reported]

## 2. Attack Techniques

- The intruder called admin functions with credentials from an internal development server. How they leaked is undisclosed. [Reported] ([NBNTV (내외경제TV) report (2026.12.22)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029551))
- Where we looked: NBNTV (내외경제TV) report.

## 3. Prevention Checkpoints

- **Development server:** Keep production credentials off development servers.
- **Sensitive data:** Encrypt political leanings apart from account data and log DB access.

## References

- NBNTV (내외경제TV) report (2026.12.22): https://www.nbntv.co.kr/news/articleView.html?idxno=4029551

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
