# [Incident Record] Hana Savings Bank (하나저축은행) (mobile web customer re-verification system)

> Summary: 552 customers, 19 data fields including resident registration numbers. Abnormal external access to the mobile web customer re-verification system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1119-HANA-SAVINGS |
| Target | Hana Savings Bank (mobile web customer re-verification system) |
| Category | Domestic |
| Occurred | 11.16 |
| Disclosed | 11.19 |
| Type | Web system intrusion |
| Damage | 552 customers, 19 data fields including resident registration numbers |
| Cause | Abnormal external access to the mobile web customer re-verification system |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.16: The bank detected abnormal external access to the mobile web 'customer re-verification' system and blocked the IP. [Reported]
- 11.19: It posted an apology on its website announcing the leak of 19 data fields of 552 customers, including name, resident registration number, workplace and home address. Those affected were notified individually. [Reported]
- 11.24: It was reported that the bank had reported to the FSS and others, set up a response team and a damage relief center, and was investigating whether further data was leaked. [Reported]

## 2. Attack Techniques

- The target was the mobile web customer re-verification (KYC re-verification) system, and the bank did not disclose the intrusion method. [Reported] ([Yonhap News (연합뉴스) (Korean Center (한민족센터)), Hana Savings Bank also breached… personal data of 552 customers leaked (2026.11.24)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1444401))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: SBS Biz; Yonhap News (Korean Center)

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check identity verification and object-level authorization (IDOR) on the internet-facing customer re-verification screens. (based on inferred path)
- **Detection:** Put rules detecting bulk and sequential queries per customer number across the whole mobile web.

## References

- SBS Biz, Savings bank breached again… personal data of 552 Hana Savings Bank customers leaked (2026.11.24): https://biz.sbs.co.kr/amp/article/20000348637
- Yonhap News (Korean Center), Hana Savings Bank also breached… personal data of 552 customers leaked (2026.11.24): https://www.koreancenter.or.kr/news/articleView.html?idxno=1444401

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
