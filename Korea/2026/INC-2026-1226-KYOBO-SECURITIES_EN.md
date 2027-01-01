# [Incident Record] Kyobo Securities (교보증권) (website no-login inquiry service)

> Summary: 857 customers and 135 employees: IDs, phone numbers, some names, addresses, emails. Repeated access from an outside IP to a no-login inquiry service.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1226-KYOBO-SECURITIES |
| Target | Kyobo Securities (교보증권) (website no-login inquiry service) |
| Category | Domestic |
| Occurred | 12.25 |
| Disclosed | 12.26 |
| Type | Abuse of an inquiry function |
| Damage | 857 customers and 135 employees: IDs, phone numbers, some names, addresses, emails |
| Cause | Repeated access from an outside IP to a no-login inquiry service |
| Impact Scale | Small |
| Attack Cost | Low |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-29 |

## 1. Incident Overview

- 12.25, about 01:54: An outside IP repeatedly accessed the no-login inquiry service. [Reported]
- 12.25, about 16:23: Detected some 14.5 hours later; the IP and service were blocked. [Reported]
- Reported to the FSC, FSS, PIPC and KISA on 12.26 and disclosed on 12.28. [Reported]
- For some customers, encrypted unique ID numbers and account names were included. The total is 992 people. [Reported]

## 2. Attack Techniques

- The no-login inquiry function appears to have been called automatically to pull data. [Inferred] ([Daily Secu, 992 people leaked via Kyobo Securities no-login service (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210565))
- Which query was abused, and how employee data was reached, are undisclosed. [Reported] ([Daily Secu, 992 people leaked via Kyobo Securities no-login service (2026.12.28)](https://www.dailysecu.com/news/articleView.html?idxno=210565))
- Where we looked: Daily Secu, Nocut News, Boan News, Naeoe Gyeongje TV.

## 3. Prevention Checkpoints

- **No-login inquiries:** List every inquiry API open without login and strip personal data from responses.
- **Bulk queries:** Block repeated queries from one IP within minutes, and keep alerts on during holidays.

## References

- Daily Secu, 992 people leaked via Kyobo Securities no-login service (2026.12.28): https://www.dailysecu.com/news/articleView.html?idxno=210565
- Nocut News, Kyobo Securities hacked on Christmas (2026.12.28): https://www.nocutnews.co.kr/news/6628026
- Boan News, 857 Kyobo Securities customers leaked (2026.12.28): https://www.boannews.com/news/articleView.html?idxno=148280

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
