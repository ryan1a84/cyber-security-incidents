# [Incident Record] SC First Bank (SC제일은행) (internet banking add-on service)

> Summary: Internet banking IDs and deposit/withdrawal account numbers of 236 customers. Abnormal lookup attempts on an internet banking add-on service; method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1217-SC-FIRST-BANK |
| Target | SC First Bank (internet banking add-on service) |
| Category | Domestic |
| Occurred | 12.13 |
| Disclosed | 12.17 |
| Type | Abnormal lookups |
| Damage | Internet banking IDs and deposit/withdrawal account numbers of 236 customers |
| Cause | Abnormal lookup attempts on an internet banking add-on service; method undisclosed |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-18 |

## 1. Incident Overview

- 12.13: In the evening there were abnormal lookup attempts on an internet banking add-on service. The bank became aware on 12.14. [Reported]
- 12.17: The bank announced the leak of internet banking IDs and deposit/withdrawal account numbers of 236 customers. [Reported]
- 12.17: The bank said it suspended the related service, blocked suspicious IPs and raised its security detection scenarios to the highest level. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. The only explanation is abnormal lookup attempts on the add-on service. [Reported] ([Boannews (보안뉴스), SC First Bank leaks data of 236 customers... hack targeting internet banking add-on service (2026.12.17)](https://www.boannews.com/news/articleView.html?idxno=148068))
- Given that IDs and account numbers were exposed through lookup attempts, authorization checks in the add-on service's lookup function may have been weak. [Inferred]
- Where we looked: Boannews report, Dailysecu December list.

## 3. Prevention Checkpoints

- **Add-on service lookup function:** On every lookup request, verify on the server that the account belongs to the logged-in user. (based on inferred path)
- **Lookup anomaly detection:** Cut off repeated lookups from a single IP or session at a threshold.

## References

- Boannews, SC First Bank leaks data of 236 customers... hack targeting internet banking add-on service (2026.12.17): https://www.boannews.com/news/articleView.html?idxno=148068

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
