# [Incident Record] Advantech Korea (어드밴텍케이알) (industrial computers; Taiwan HQ CRM and online store)

> Summary: Korean customers' names, emails, business registration details, orders; scale undisclosed. Unauthorized access to HQ CRM and online store systems.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1226-ADVANTECH-KR |
| Target | Advantech Korea (어드밴텍케이알) (industrial computers; Taiwan HQ CRM and online store) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.26 |
| Type | Unauthorized access |
| Damage | Korean customers' names, emails, business registration details, orders; scale undisclosed |
| Cause | Unauthorized access to HQ CRM and online store systems |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- About 12.17: Systems run by the Taiwan HQ, the CRM and the online store integration, were accessed. [Official]
- About 12.24: HQ told the Korean unit of the leak. The unit issued its notice on 12.26. [Official]
- Business registration details include the representative's date of birth. Card numbers were masked. [Official]
- The Gentlemen claims about 1TB, and Chaos claimed about 500GB in September. No link to this leak is confirmed. [Claimed]

## 2. Attack Techniques

- HQ froze compromised accounts, revoked access and sessions, removed unauthorized external connections, and revoked payment integration keys. [Official] ([Advantech Korea, Data leak notice (2026.12.26)](https://www.advantech.com/ko-kr/resources/news/%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4-%EC%9C%A0%EC%B6%9C-%ED%86%B5%EC%A7%80%EB%AC%B8))
- The account freeze and removed connections suggest that accounts or integrations were used. [Inferred] ([Advantech Korea, Data leak notice (2026.12.26)](https://www.advantech.com/ko-kr/resources/news/%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4-%EC%9C%A0%EC%B6%9C-%ED%86%B5%EC%A7%80%EB%AC%B8))
- Where we looked: Advantech Korea notice, TechWorld.

## 3. Prevention Checkpoints

- **HQ systems:** Put a deadline in the contract for HQ to notify the Korean unit.
- **CRM integrations:** Review connected apps and cut unused ones. (based on the inferred path)

## References

- Advantech Korea, Data leak notice (2026.12.26): https://www.advantech.com/ko-kr/resources/news/%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4-%EC%9C%A0%EC%B6%9C-%ED%86%B5%EC%A7%80%EB%AC%B8
- TechWorld, Advantech hack and Korean customer data leak (2026.12.30): https://www.epnc.co.kr/news/articleView.html?idxno=411936

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
