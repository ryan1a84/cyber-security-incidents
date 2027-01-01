# [Incident Record] Toss Payments (토스페이먼츠) (PaynowBiz internal test merchant)

> Summary: Names, user IDs, masked card numbers and test payment records; number of people undisclosed. Queried with an API key exposed in a sample file in a public repository (company estimate).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1227-TOSS-PAYMENTS-PAYNOWBIZ |
| Target | Toss Payments (토스페이먼츠) (PaynowBiz internal test merchant) |
| Category | Domestic |
| Occurred | 12.24 |
| Disclosed | 12.27 |
| Type | Abuse of exposed key |
| Damage | Names, user IDs, masked card numbers and test payment records; number of people undisclosed |
| Cause | Queried with an API key exposed in a sample file in a public repository (company estimate) |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-28 |

## 1. Incident Overview

- Confirmed through a single outlet, Korea Credit News. The company's notice list (checked 12.28) shows no notice on this incident. [Reported]
- 12.24 08:09–09:10: An outsider queried payment and settlement records of a test merchant. The company confirmed the leak on 12.26. [Reported]
- The company said full card numbers, expiry dates, CVCs and passwords were not included and no financial loss was found. [Reported]
- The notice does not give the number of people. The disclosure date is the date of the first report. [Reported]
- Recorded separately from the September merchant key case (INC-2026-0909-TOSS-PAYMENTS) because the timing and the exposed key differ. [Inferred]
- The notice does not say whether it is linked to the Toss Nightfall case of the same day (INC-2026-1227-TOSS-NIGHTFALL). [Reported]

## 2. Attack Techniques

- The attacker queried the records with the API key of an internal PaynowBiz (페이나우비즈) test merchant. [Reported] ([Korea Credit News (한국신용신문), Toss breached again, staff data leaked (2026.12.27)](https://www.creditnews.kr/news/articleView.html?idxno=34043))
- The company believes the key was exposed because it was included in an integration sample file in an external public repository. [Reported] ([Korea Credit News (한국신용신문), Toss breached again, staff data leaked (2026.12.27)](https://www.creditnews.kr/news/articleView.html?idxno=34043))
- The key was revoked or replaced and suspicious IPs were blocked. [Reported] ([Korea Credit News (한국신용신문), Toss breached again, staff data leaked (2026.12.27)](https://www.creditnews.kr/news/articleView.html?idxno=34043))
- Where we looked: Korea Credit News, the Toss Payments notice list, and Toss coverage by Daily Secu, Boannews, Korea Economic Daily, The Elec and NBN TV (no mention of this incident). The notice itself was not read.

## 3. Prevention Checkpoints

- **Sample code:** Scan for keys before publishing to a public repository; if a key is already out, revoke it first rather than just deleting the file. (based on the inferred path)
- **Test merchants:** Keep them apart from production data and do not run test payments with real names or cards.
- **Query APIs:** Bind each key to calling IPs and a query scope, and alert on settlement queries from unfamiliar IPs.

## References

- Korea Credit News (한국신용신문), Toss breached again, staff data leaked (2026.12.27): https://www.creditnews.kr/news/articleView.html?idxno=34043

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
