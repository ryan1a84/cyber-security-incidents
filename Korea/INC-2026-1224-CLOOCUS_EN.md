# [Incident Record] Cloocus (클루커스) (cloud MSP, internal business system)

> Summary: Names, emails and contacts for seminars and events; scale undisclosed. Abnormal access to an internal system; marketing contact file leaked.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-CLOOCUS |
| Target | Cloocus (클루커스) (cloud MSP, internal business system) |
| Category | Domestic |
| Occurred | 12.4 |
| Disclosed | 12.24 |
| Type | Abnormal access to business system |
| Damage | Names, emails and contacts for seminars and events; scale undisclosed |
| Cause | Abnormal access to an internal system; marketing contact file leaked |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.4: An outside attacker accessed an internal business system. [Reported]
- Later checks confirmed the leak and people were texted. KISA and the PIPC were told. [Reported]
- The report does not mention any impact on customer clouds. [Reported]

## 2. Attack Techniques

- It blocked the suspect account, changed all passwords, revoked tokens and tightened MFA. [Reported] ([Digital Daily, Cloocus internal system hacked, contacts leaked (2026.12.24)](https://www.ddaily.co.kr/page/view/2026122413294504916))
- The response suggests an account or token was used. [Inferred] ([Digital Daily, Cloocus internal system hacked, contacts leaked (2026.12.24)](https://www.ddaily.co.kr/page/view/2026122413294504916))
- Where we looked: Digital Daily, Cloocus newsroom (no notice).

## 3. Prevention Checkpoints

- **Work accounts:** Shorten token life and re-authenticate new devices. (based on inferred path)
- **MSP customers:** Check recent logins of delegated admin accounts.

## References

- Digital Daily, Cloocus internal system hacked, contacts leaked (2026.12.24): https://www.ddaily.co.kr/page/view/2026122413294504916

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
