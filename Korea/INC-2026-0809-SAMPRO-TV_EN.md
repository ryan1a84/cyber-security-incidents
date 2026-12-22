# [Incident Record] eBroadcasting (Sampro TV app)

> Summary: About 460,000 records, including 2,972 bank account records and 317 masked card numbers. An outsider used the app to view other members' data without authorization (technique undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0809-SAMPRO-TV |
| Target | eBroadcasting (이브로드캐스팅) (Sampro TV (삼프로TV) app) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 8.9 |
| Type | Unauthorized app access |
| Damage | About 460,000 records, including 2,972 bank account records and 317 masked card numbers |
| Cause | An outsider used the app to view other members' data without authorization (technique undisclosed) |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Early August: The company confirmed signs that an external actor illegally accessed the Sampro TV app and viewed other members' data without authorization. [Official]
- 8.9: The company posted a notice of the leak on its website and said it had reported to the PIPC and KISA. The leak is about 460,000 records (estimated), including 2,972 bank account records, 317 credit card records (card issuer and half-masked number) and 2 addresses. [Reported]
- 8.10: The company explained that leaked items vary by member and include name, profile, mobile number, email, address, bank account, device information and service usage records, and that resident registration numbers were not collected and so not leaked. [Reported]

## 2. Attack Techniques

- The company only said that an external actor illegally accessed the app and viewed other members' data without authorization; it did not disclose the specific intrusion technique. [Reported] ([Boannews (보안뉴스), Leak hits economics/investment platform... Sampro TV posts personal data leak notice (2026.8.10)](http://www.boannews.com/news/articleView.html?idxno=145084))
- As a response, it said it blocked the access path, strengthened security settings and ran an external security assessment. [Reported] ([ZDNet Korea (지디넷코리아), 'Sampro TV' app personal data leak… about 460,000 records including bank account information (2026.8.10)](https://zdnet.co.kr/view/?no=20260810091427))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: general search on the Sampro TV leak; Boannews and ZDNet 8.10 articles

## 3. Prevention Checkpoints

- **Cause undisclosed:** Fully audit whether the server checks that the requester and the target member are the same when app APIs return member data. (based on inferred path)
- **Cause undisclosed:** Alert on and block one account/IP querying multiple members' data in a row, and split bank account/card data into a separate API returned only after re-authentication. (based on inferred path)

## References

- Boannews, Leak hits economics/investment platform... Sampro TV posts personal data leak notice (2026.8.10): http://www.boannews.com/news/articleView.html?idxno=145084
- ZDNet Korea, 'Sampro TV' app personal data leak… about 460,000 records including bank account information (2026.8.10): https://zdnet.co.kr/view/?no=20260810091427

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
