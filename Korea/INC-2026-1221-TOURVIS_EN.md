# [Incident Record] Tidesquare (타이드스퀘어) (travel platform Tourvis)

> Summary: Members' name, ID, member number, mobile, email and status; scale undisclosed. A security flaw was used to bypass the login check and query data for about 6.5 hours.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1221-TOURVIS |
| Target | Tidesquare (타이드스퀘어) (travel platform Tourvis) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.21 |
| Type | Login check bypass |
| Damage | Members' name, ID, member number, mobile, email, member status; scale undisclosed |
| Cause | Security flaw used to bypass the login check, then customer data queried |
| Impact Scale | Medium |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.17 around 23:00 to 12.18 around 05:30: For about 6.5 hours an outside attacker bypassed the login check and queried customer data. It was noticed around 00:41 on 12.18. [Reported]
- The company suspended the related servers, blocked the attack path and IPs, and invalidated all login credentials issued during the attack. It reported to the PIPC and KISA. [Reported]
- 12.21: It emailed customers. Affected: name, ID, member number, mobile, email and member status; payment and card data were not included. The number was not disclosed; reports said it could grow because Tourvis is partnered with Kakao, Naver, SK Telecom and others. [Reported]

## 2. Attack Techniques

- An outside attacker used a service security flaw to bypass the login check and then viewed customer data. The flaw type was not disclosed. [Reported] ([Boannews, [단독] 여행 플랫폼 '투어비스', 보안 취약점 악용 공격으로 고객 개인정보 유출 (2026.12.21)](http://www.boannews.com/news/articleView.html?idxno=148132))
- Invalidating all login credentials issued during the attack suggests the login token or session issuing process may have been abused. [Inferred] ([Boannews, same article](http://www.boannews.com/news/articleView.html?idxno=148132))
- Where we looked: Boannews report. The company's email itself was not obtained.

## 3. Prevention Checkpoints

- **Login check:** Have APIs that return member data verify the token's signature, expiry and owner on the server every time.
- **Detection:** Alert at once when one source queries many members' data in a row at night. This querying went on for over 6 hours.

## References

- Boannews (보안뉴스), [단독] 여행 플랫폼 '투어비스', 보안 취약점 악용 공격으로 고객 개인정보 유출 (2026.12.21): http://www.boannews.com/news/articleView.html?idxno=148132

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
