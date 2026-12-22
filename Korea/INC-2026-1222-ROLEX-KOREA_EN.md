# [Incident Record] Rolex Korea (한국로렉스) (Swiss headquarters IT systems)

> Summary: Possible leak of Korean customers' name, date of birth, contacts, address and email. Unauthorized access to Swiss HQ IT systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-ROLEX-KOREA |
| Target | Rolex Korea (한국로렉스) (Swiss headquarters IT systems) |
| Category | Domestic |
| Occurred | Early Dec |
| Disclosed | 12.22 |
| Type | Unauthorized outside access |
| Damage | Possible leak of Korean customers' name, date of birth, phone, address, email; scale undisclosed |
| Cause | Unauthorized outside access to HQ IT systems; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- Early December: There was unauthorized outside access to some IT systems run by the Swiss HQ (Rolex SA). [Reported]
- 12.22: Rolex Korea sent a customer notice. Name, date of birth, phone, address and email were affected; passwords, bank accounts and payment data were said not to be accessed. The number of Korean customers affected was not disclosed. [Reported]
- It said it isolated systems, rotated credentials, brought in an outside response firm and reported to the regulator. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. The company only said 'unauthorized outside access'. [Reported] ([Boannews, 명품 시계 롤렉스, 국내 고객 개인정보 유출... 본사 시스템 무단 접근 (2026.12.22)](https://www.boannews.com/news/articleView.html?idxno=148181))
- Where we looked: Boannews and News1 reports, searches on the Rolex Korea notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** When Korean customer data sits on overseas HQ systems, have the Korean entity receive the stored fields and access logs directly.
- **Customer notice:** Impersonation calls aimed at luxury buyers may rise, so list the official contact channels in the notice.

## References

- Boannews, 명품 시계 롤렉스, 국내 고객 개인정보 유출... 본사 시스템 무단 접근 (2026.12.22): https://www.boannews.com/news/articleView.html?idxno=148181
- News1, 명품 시계 롤렉스도 뚫렸다…국내 고객 개인정보 유출 (2026.12.22): https://www.news1.kr/industry/distribution/6395762

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
