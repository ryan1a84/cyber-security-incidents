# [Incident Record] Ikais (이카이스) (language learning platform MYPOOL)

> Summary: Members' email, phone, password, login token and more leaked. Forged login data used on the business admin system, and a course search flaw exploited.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-MYPOOL |
| Target | Ikais (이카이스) (language learning platform MYPOOL) |
| Category | Domestic |
| Occurred | 10.06 |
| Disclosed | 12.17 |
| Type | Forged login data and search flaw exploited |
| Damage | Members' email, name, phone, password, login token, learning records etc.; scale undisclosed |
| Cause | Business admin system accessed with forged login data; course search flaw exploited |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- 10.6–10.7: Member lists were queried without authorization in the business admin system. Email, name, nickname, phone, affiliated company and more were affected; passwords were not. [Reported]
- 10.15–10.30: A second attack leaked member number, learning records, device and push data, SNS login links, login tokens and passwords. On 10.15 and 10.18 the corporate learning-status screen was also viewed without authorization. [Reported]
- Noticed on 12.16 (71 days after the first query); apology posted and reported to the PIPC and KISA on 12.17. The number affected is under investigation. [Reported]

## 2. Attack Techniques

- An outside attacker entered the business admin system with forged login data and took member lists. [Reported] ([Dailysecu, 외국어 학습 플랫폼 '마이풀' 해킹…회원 개인정보·비밀번호·로그인 토큰 유출 (2026.12.23)](https://www.dailysecu.com/news/articleView.html?idxno=210447))
- Separately, a security flaw in the course search function was exploited. The flaw type was not disclosed. [Reported] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210447))
- 'Forged login data' suggests the server did not properly verify the token signature or session owner. [Inferred]
- Where we looked: Dailysecu report, searches on the company notice.

## 3. Prevention Checkpoints

- **Business admin system:** Verify admin tokens' signature, expiry and owner on the server every time, and open it only via the internal network and MFA.
- **Search function:** Validate course search input and block member data from being returned.
- **Detection:** It took 71 days from the first query to notice. Alert on bulk queries of admin screens.

## References

- Dailysecu, 외국어 학습 플랫폼 '마이풀' 해킹…회원 개인정보·비밀번호·로그인 토큰 유출 (2026.12.23): https://www.dailysecu.com/news/articleView.html?idxno=210447

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
