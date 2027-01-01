# [Incident Record] Himeji City (transit subsidy digital ticket, contractor Giftpad, Japan)

> Summary: 41,443 taxi user and 949 operator records incl. temporary passwords. Flawed access restriction on the admin screen, login with an admin account.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-HIMEJI-GIFTPAD |
| Target | Himeji City (transit subsidy digital ticket, contractor Giftpad, Japan) |
| Category | Overseas |
| Occurred | 12.5 |
| Disclosed | 12.08 |
| Type | Supply chain |
| Damage | 41,443 taxi user and 949 operator records incl. temporary passwords |
| Cause | Flawed access restriction on the admin screen, login with an admin account |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- 12.5 19:54 to 19:56: A third party logged in to the admin screen and downloaded user and operator lists. [Official]
- Names, birth dates, addresses, phones, login IDs and temporary passwords are included. No card data is held. [Official]
- Giftpad put the total at 42,492 on 12.10. It did not explain the 100-record gap from the city's count. [Reported]
- The contractor and system differ from the Himeji Point incident disclosed on 12.25 (INC-2026-1225-HIMEJI-POINT). [Official]

## 2. Attack Techniques

- The admin screen's access restriction was flawed, and the attacker logged in with an admin account. [Official] ([Himeji City, notice on the transit subsidy ticket system leak (2026.12.08)](https://www.city.himeji.lg.jp/shisei/0000034907.html))
- How the admin account was obtained is undisclosed. Giftpad is still investigating the root cause. [Reported] ([Security Lab, ギフトパッドにサイバー攻撃、42,492件の個人情報が漏洩 (2026.12.10)](https://rocket-boys.co.jp/security-measures-lab/giftpad-traffic-digital-ticket-data-breach-42492-20261210/))
- Where we looked: Himeji City notice, Security Lab.

## 3. Prevention Checkpoints

- **Admin screen:** Require IP limits and MFA together, and separate approval for list downloads.
- **Temporary passwords:** Expire accounts not yet activated and never store temporary passwords in plaintext.

## References

- Himeji City, notice on the transit subsidy ticket system leak (2026.12.08): https://www.city.himeji.lg.jp/shisei/0000034907.html
- Security Lab, ギフトパッドにサイバー攻撃、42,492件の個人情報が漏洩 (2026.12.10): https://rocket-boys.co.jp/security-measures-lab/giftpad-traffic-digital-ticket-data-breach-42492-20261210/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
