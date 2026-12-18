# [Incident Record] AIRS Medical (에어스메디컬)

> Summary: 12,997 people (589 in Korea), some patient examination information. Cloud privileges obtained via a remote support path; Salesforce data exfiltrated.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1203-AIRS-MEDICAL |
| Target | AIRS Medical |
| Category | Domestic |
| Occurred | 11.27–11.29 |
| Disclosed | 12.3 |
| Type | Abuse of remote support path |
| Damage | 12,997 people (589 in Korea), some patient examination information |
| Cause | Cloud privileges obtained via a remote support path; Salesforce data exfiltrated |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Cloud privileges obtained via a remote support path; Salesforce data exfiltrated
- Night of 11.27: account created in the service; cloud privileges obtained via the remote support path [Official]
- 11.28–29: Salesforce emails viewed and files exfiltrated [Official]
- 11.30 detected while investigating an account lockout; reported to KISA on 12.1 and to the PIPC on 12.2 [Reported]

## 2. Attack Techniques

- Most exfiltrated files were picked out by keyword searches for 'password' and 'access key'. [Reported] ([Dailysecu (데일리시큐), AIRS Medical breached via remote support path (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209919))
- The goal appears to have been obtaining access information (credentials) for other systems. [Inferred] ([Dailysecu, AIRS Medical breached via remote support path (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209919))
- On the afternoon of November 30, while looking into the cause of an employee account lockout, the company found the intrusion by cross-checking access logs. [Reported] ([Dailysecu, AIRS Medical breached via remote support path (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209919))
- It suspended the attacker-created account and changed all Salesforce access information. [Official] ([Dailysecu, AIRS Medical breached via remote support path (2026.12.3)](https://www.dailysecu.com/news/articleView.html?idxno=209919))
- Salesforce was used for customer support and sales, and contained examination information that hospitals sent with technical support requests. [Reported] ([Dailymedi (데일리메디), AIRS Medical leaks examination information of 27 patients (2026.12.9)](https://dailymedi.com/news/news_view.php?wr_id=943457))

## 3. Prevention Checkpoints

- **Remote support path:** Block service accounts created externally from using the remote support path.
- **Salesforce searches:** Alert on keyword searches for passwords and access keys and on bulk downloads.
- **Customer support data:** Delete hospital examination information and access information accumulated in Salesforce.

## References

- Dailysecu, AIRS Medical breached via remote support path… personal data of 12,997 patients leaked (2026.12.3): https://www.dailysecu.com/news/articleView.html?idxno=209919
- NBN TV (내외경제TV), AIRS Medical leaks information of 12,997 patients (2026.12.3): https://www.nbntv.co.kr/news/articleView.html?idxno=4028348
- Dailymedi, AIRS Medical leaks examination information of 27 patients (2026.12.9): https://dailymedi.com/news/news_view.php?wr_id=943457

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
