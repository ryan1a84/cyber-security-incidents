# [Incident Record] The White Communication (더화이트커뮤니케이션) (customer support SaaS)

> Summary: Six account items of client managers and agents incl. token keys; end-customer data under investigation. Development PC breached, then production systems and cloud storage accessed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-TWC-EASYAI |
| Target | The White Communication (더화이트커뮤니케이션) (customer support SaaS) |
| Category | Domestic |
| Occurred | 12.20 |
| Disclosed | 12.22 |
| Type | Development PC compromise |
| Damage | Six account items of client managers and agents incl. token keys; end-customer data under investigation |
| Cause | Development PC breached, then production systems and cloud storage accessed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-24 |

## 1. Incident Overview

- 12.20: The intrusion lasted from about 1:30 p.m. to 8:10 p.m.; the company found it the same day. [Official]
- 12.22: A notice was posted. Leaked items: ID, email, name, hashed password, token key and locked OTP password. [Official]
- End-customer phone verification data and some clients' consultation records are being checked. [Official]

## 2. Attack Techniques

- The attacker breached an internal development PC, then reached production systems and cloud storage. [Official] ([The White Communication notice (2026.12.22)](https://thewc.co.kr/dipi_popup_maker/twc-notice/))
- Credentials on the development PC may have been used. [Inferred]
- Where we looked: The White Communication notice, NBNTV (내외경제TV) report.

## 3. Prevention Checkpoints

- **Development PCs:** Do not store production keys on development PCs; allow production access only from separate devices with MFA. (based on inferred path)
- **Client companies:** Companies using this service should reissue integration tokens and review access logs.

## References

- The White Communication notice (2026.12.22): https://thewc.co.kr/dipi_popup_maker/twc-notice/
- NBNTV (내외경제TV) report (2026.12.24): https://www.nbntv.co.kr/news/articleView.html?idxno=4029642

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
