# [Incident Record] Shogakukan (publisher, Shogakukan ID accounts, Japan)

> Summary: Emails and names of an estimated 2.28 million may have leaked, plus some purchase and delivery data. Server entered with stolen admin credentials.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-SHOGAKUKAN-ID |
| Target | Shogakukan (publisher, Shogakukan ID accounts, Japan) |
| Category | Overseas |
| Occurred | 12.25 detected |
| Disclosed | 12.29 |
| Type | Admin account takeover |
| Damage | Emails and names of an estimated 2.28 million may have leaked, plus some purchase and delivery data |
| Cause | Server entered with stolen admin credentials |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.25: Suspicious access was found and Shogakukan ID and related services were suspended. [Reported]
- 12.29: It was disclosed. The 2.28 million is an estimate of those possibly affected; the actual number is under review. Card data is excluded. [Reported]
- In November it disclosed a separate possible leak of about 1.99 million records. [Reported]

## 2. Attack Techniques

- The attacker entered with improperly obtained admin credentials. How they were obtained is undisclosed. [Reported] ([Shogakukan, notice of possible personal data leak (2026.12.29)](https://www.shogakukan.co.jp/news/477810))
- Where we looked: Shogakukan notice, Business+IT.

## 3. Prevention Checkpoints

- **Admin accounts:** Require both MFA and IP limits for server admin access.
- **Repeat:** This is the second in about a month. Replace all admin credentials at once after a first breach.

## References

- Shogakukan, notice of possible personal data leak (2026.12.29): https://www.shogakukan.co.jp/news/477810
- Business+IT, Shogakukan entered with admin credentials (2026.12.29): https://www.sbbit.jp/article/cont1/189786

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
