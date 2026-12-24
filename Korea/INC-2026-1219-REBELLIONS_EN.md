# [Incident Record] Rebellions (리벨리온) (AI chips)

> Summary: Customer ID, name, password hash, email and account dates; scale undisclosed. Unauthorized access to some systems with stolen credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1219-REBELLIONS |
| Target | Rebellions (리벨리온) (AI chips) |
| Category | Domestic |
| Occurred | 12.16–12.17 |
| Disclosed | 12.19 |
| Type | Use of stolen credentials |
| Damage | Customer ID, name, password hash, email and account dates; scale undisclosed |
| Cause | Unauthorized access to some systems with stolen credentials |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.16–12.17: There was unauthorized access to some information systems. [Official]
- 12.19: A notice was posted. No sign of publication or misuse was confirmed. [Official]

## 2. Attack Techniques

- The attacker used stolen credentials. How they were stolen is undisclosed. [Official] ([Rebellions notice on personal data leak (2026.12.19)](https://kr.rebellions.ai/notice/%ea%b0%9c%ec%9d%b8%ec%a0%95%eb%b3%b4-%ec%9c%a0%ec%b6%9c-%ea%b4%80%eb%a0%a8-%ec%95%88%eb%82%b4/))
- Where we looked: Rebellions notice on personal data leak, NBNTV (내외경제TV) report.

## 3. Prevention Checkpoints

- **Credentials:** Require MFA on portal admin accounts and block or flag logins from new locations.
- **Password hashes:** Reset all user passwords once hashes leak.

## References

- Rebellions notice on personal data leak (2026.12.19): https://kr.rebellions.ai/notice/%ea%b0%9c%ec%9d%b8%ec%a0%95%eb%b3%b4-%ec%9c%a0%ec%b6%9c-%ea%b4%80%eb%a0%a8-%ec%95%88%eb%82%b4/
- NBNTV (내외경제TV) report (2026.12.23): https://www.nbntv.co.kr/news/articleView.html?idxno=4029635

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
