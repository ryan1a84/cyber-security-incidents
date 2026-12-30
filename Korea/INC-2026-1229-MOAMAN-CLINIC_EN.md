# [Incident Record] Moaman Clinic (모아만의원) (hair transplant, global website)

> Summary: Six fields of consultation applicants, such as name, contact and concern area, may have leaked; scale undisclosed. Credentials of a notification messenger bot exposed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1229-MOAMAN-CLINIC |
| Target | Moaman Clinic (모아만의원) (hair transplant, global website) |
| Category | Domestic |
| Occurred | 12.23 |
| Disclosed | 12.29 |
| Type | Abuse of exposed key |
| Damage | Six fields of consultation applicants, such as name, contact and concern area, may have leaked; scale undisclosed |
| Cause | Credentials of a notification messenger bot exposed |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- 12.23 around 12:05: An outsider used the messenger bot for consultation alerts. [Reported]
- The credentials were replaced and the bot deleted. Alerts now mask personal data, and KISA was told. No leak is confirmed. [Reported]

## 2. Attack Techniques

- Exposed messenger bot credentials were used. Where they were exposed is undisclosed. [Reported] ([Naeoe Economic TV, possible Moaman Clinic leak (2026.12.29)](https://www.nbntv.co.kr/news/articleView.html?idxno=4029920))
- Where we looked: Naeoe Economic TV.

## 3. Prevention Checkpoints

- **Bot tokens:** Search page source and repositories for messenger bot tokens and replace them.
- **Alerts:** Send only a ticket number, not names or symptoms.

## References

- Naeoe Economic TV, possible Moaman Clinic leak (2026.12.29): https://www.nbntv.co.kr/news/articleView.html?idxno=4029920

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
