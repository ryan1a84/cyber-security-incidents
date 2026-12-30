# [Incident Record] Parking.sg (government parking app back office, Singapore)

> Summary: 47,820 parking records covering 38,679 plates. Unused passwordless login left on; six APIs lacked authorization.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-PARKING-SG |
| Target | Parking.sg (government parking app back office, Singapore) |
| Category | Overseas |
| Occurred | 12.12 |
| Disclosed | 12.14 |
| Type | Data leak |
| Damage | 47,820 parking records covering 38,679 plates |
| Cause | Unused passwordless login left on; six APIs lacked authorization |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-30 |

## 1. Incident Overview

- Singapore's Open Government Products disclosed on Dec 14 that the Parking.sg back office was accessed, and published a technical report on Dec 15. [Reported]
- Plate numbers, vehicle type, location, times and fees were viewed, but no names, phones, ID numbers or payment data. [Reported]

## 2. Attack Techniques

- An unused passwordless login was enabled in Auth0, so outsiders could self-register and obtain access tokens. [Reported] ([iThome, 新加坡政府停車管理系統遭人利用ARTEX攻擊，揭露登入設定與API授權兩大缺失 (2026.12)](https://www.ithome.com.tw/news/181390))
- On December 12 the attacker created an account at 19:45, read records from 19:47 to 20:06, and was blocked at the web application firewall at 20:07. [Official] ([OGP, Parking.sg security incident: how did it happen (2026.12.15)](https://opengovsg.substack.com/p/parkingsg-security-incident-how-did))
- Six read-only APIs checked only token validity and agency filtering was done in the frontend, allowing cross-agency access. [Reported] ([iThome, 新加坡政府停車管理系統遭人利用ARTEX攻擊，揭露登入設定與API授權兩大缺失 (2026.12)](https://www.ithome.com.tw/news/181390))
- Indicators listed ARTEX, an autonomous AI penetration tool. Successful reads did not trip monitoring based on error rates. [Reported] ([iThome, 新加坡政府停車管理系統遭人利用ARTEX攻擊，揭露登入設定與API授權兩大缺失 (2026.12)](https://www.ithome.com.tw/news/181390))
- Where we looked: OGP technical report, iThome.

## 3. Prevention Checkpoints

- **Turn off unused logins:** Review enabled login methods and self-signup in the identity provider every quarter and disable unused ones.
- **Authorize on the server:** Every API should check the caller's agency and rights on the server with default deny.
- **Monitor successful reads:** Alert on sudden volume per account, not only on errors.

## References

- iThome, 新加坡政府停車管理系統遭人利用ARTEX攻擊，揭露登入設定與API授權兩大缺失 (2026.12.16): https://www.ithome.com.tw/news/181390
- OGP, Parking.sg security incident: how did it happen (2026.12.15): https://opengovsg.substack.com/p/parkingsg-security-incident-how-did

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
