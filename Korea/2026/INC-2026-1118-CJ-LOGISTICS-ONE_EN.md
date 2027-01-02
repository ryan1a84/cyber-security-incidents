# [Incident Record] CJ Logistics (CJ대한통운) (O-NE chatbot (오네 챗봇))

> Summary: Recipients' names and neighborhood-level addresses may have been viewed; scale not finalized. Abnormal automated bulk requests to the O-NE chatbot.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1118-CJ-LOGISTICS-ONE |
| Target | CJ Logistics (O-NE chatbot) |
| Category | Domestic |
| Occurred | 11.16 |
| Disclosed | 11.18 |
| Type | Automated bulk queries via chatbot |
| Damage | Recipients' names and neighborhood-level addresses may have been viewed; scale not finalized |
| Cause | Abnormal automated bulk requests to the O-NE chatbot |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 11.16: While analyzing the O-NE chatbot server logs and part of the DB, the company found abnormal automated bulk access. [Reported]
- 11.18: The company posted a notice of the suspected leak on its website and said recipients' names and neighborhood-level information may have been viewed, but that it believed resident registration numbers, CI and mobile phone numbers were not leaked. [Reported]
- 11.18: It said whether a leak occurred, its scale and those affected were still being checked, and also explained that the exposed information may not count as personal data because it is hard to identify individuals from it. [Reported]
- 12.15: In an additional notice it officially confirmed the personal data leak and added some phone numbers, which it had initially excluded, to the leaked items. It did not disclose the exposure scope or why it changed its position. [Reported]
- 12.30: CJ notified its client Thermos Korea. Thermos Korea said recipient names or district-level addresses were exposed, not phone numbers or full addresses. [Reported]

## 2. Attack Techniques

- Server log analysis found traces of automated bulk requests to the chatbot entry point. [Reported] ([Money Today Broadcasting (머니투데이방송), CJ Logistics suspects personal data leak… abnormal bulk access to 'O-NE chatbot' confirmed (2026.11.18)](https://news.mtn.co.kr/article/2026111817594394646))
- The company applied web application firewall-based detection and blocking of abnormal and excessive requests to the chatbot entry point and tightened its access control policy. [Reported] ([Money Today Broadcasting, CJ Logistics suspects personal data leak… abnormal bulk access to 'O-NE chatbot' confirmed (2026.11.18)](https://news.mtn.co.kr/article/2026111817594394646))

## 3. Prevention Checkpoints

- **Chatbot and lookup APIs:** Add identity verification to waybill and delivery lookup responses and minimize the fields returned. (based on inferred path)
- **Detection:** Put request rate limits per session, IP and waybill number in place, and detect enumeration of sequential waybill numbers. (based on inferred path)
- **Reduce damage:** Keep warning people about courier impersonation texts and calls, and use the lookup logs to pin down the affected waybills.

## References

- Money Today Broadcasting, CJ Logistics suspects personal data leak… abnormal bulk access to 'O-NE chatbot' confirmed (2026.11.18): https://news.mtn.co.kr/article/2026111817594394646
- Dailysecu (데일리시큐), CJ Logistics O-NE chatbot personal data leak confirmed… mobile phone numbers initially excluded may also have leaked (2026.12.16): https://www.dailysecu.com/news/articleView.html?idxno=210268
- Naeoe Economic TV, CJ O-NE leak: Thermos Korea notice (2027.1.1): https://www.nbntv.co.kr/news/articleView.html?idxno=4030081

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
