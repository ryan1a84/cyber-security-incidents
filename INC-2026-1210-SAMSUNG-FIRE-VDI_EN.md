# [Incident Record] Samsung Fire & Marine Insurance (삼성화재) (employee VDI)

> Summary: No personal data leaked (per the company). Signs of external access to VDI; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-SAMSUNG-FIRE-VDI |
| Target | Samsung Fire & Marine Insurance (employee VDI) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.10 |
| Type | Unauthorized access |
| Damage | No personal data leaked (per the company) |
| Cause | Signs of external access to VDI; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- On December 10 the company disclosed signs of external access to its work virtual desktops, saying no personal data was leaked [Official]. Path undisclosed.

## 2. Attack Techniques

- On December 8 it detected abnormal external access to the employees' work VDI. [Official] ([Money Today Broadcasting (머니투데이방송), Signs of breaches at LG and Samsung in succession... why are hackers targeting VDI? (2026.12.12)](https://news.mtn.co.kr/article/2026121209105644014))
- It reported to the financial authorities on December 9, the day after detection. [Official] ([Money Today Broadcasting, Signs of breaches at LG and Samsung in succession... why are hackers targeting VDI? (2026.12.12)](https://news.mtn.co.kr/article/2026121209105644014))
- Around the same time, signs of a breach also emerged in VDI operated by LG CNS, but whether it was the same attacker is unconfirmed. [Reported] ([Money Today Broadcasting, Signs of breaches at LG and Samsung in succession... why are hackers targeting VDI? (2026.12.12)](https://news.mtn.co.kr/article/2026121209105644014))
- The article noted that VDI access disguised as a legitimate employee is hard to distinguish from normal use. [Inferred] ([Money Today Broadcasting, Signs of breaches at LG and Samsung in succession... why are hackers targeting VDI? (2026.12.12)](https://news.mtn.co.kr/article/2026121209105644014))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking external access paths to employee VDI and login MFA.
- **VDI access:** Detect VDI access from unusual locations or at unusual times. (based on inferred path)

## References

- Herald Business (헤럴드경제), Samsung Fire & Marine Insurance outsourced processor leak (2026.12.2): https://biz.heraldcorp.com/article/10957078
- Global Economic (글로벌이코노믹), Signs of external breach of Samsung Fire & Marine Insurance work systems (2026.12.10): https://www.g-enews.com/article/Economy/2026/12/202612100959086874a6e8311f64_1
- Money Today Broadcasting, Signs of breaches at LG and Samsung in succession... why are hackers targeting VDI? (2026.12.12): https://news.mtn.co.kr/article/2026121209105644014

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2 · 3.8 · 4.5
