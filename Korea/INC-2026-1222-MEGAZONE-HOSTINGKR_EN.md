# [Incident Record] Megazone (메가존) (HostingKR domain service)

> Summary: Name, email and domain name of some customers who applied for domain owner/admin changes. Illegal external access; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1222-MEGAZONE-HOSTINGKR |
| Target | Megazone (메가존) (HostingKR domain service) |
| Category | Domestic |
| Occurred | 12.17 |
| Disclosed | 12.22 |
| Type | Illegal external access |
| Damage | Some customers who applied for domain owner/admin changes; name, email, domain name |
| Cause | Illegal external access; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-22 |

## 1. Incident Overview

- 12.17: There was an illegal external access attempt on the domain registration service HostingKR. The company said it blocked the access path and applied an emergency security patch right after finding out. [Reported]
- It posted a notice and apology on its website and notified customers by email. The posting date was not confirmed, so the disclosure date here is the first report (12.22). [Reported]
- The leaked items are name, email and domain name of some customers who applied for domain owner/admin changes. Phone numbers, account numbers and passwords were not included, and no domain hijacking or DNS tampering was found, it said. The number of affected customers and whether it reported to the authorities were not disclosed. [Reported]

## 2. Attack Techniques

- Only an “illegal external access attempt” was disclosed; the intrusion method and vulnerability type are undisclosed. That an “emergency security patch” was applied hints at a flaw being used, but this is not confirmed. [Inferred] ([Dailysecu, 메가존 호스팅케이알 해킹…고객 이름·이메일·도메인 정보 유출 (2026.12.22)](https://www.dailysecu.com/news/articleView.html?idxno=210411))
- Where we looked: Dailysecu report. The company notice and its posting date were not obtained.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check the exposure and patch state of screens that collect customer data, such as domain owner/admin change requests.
- **Secondary harm:** Warn customers in advance about phishing posing as domain expiry, renewal or ownership checks, and recommend domain lock.

## References

- Dailysecu (데일리시큐), 메가존 호스팅케이알 해킹…고객 이름·이메일·도메인 정보 유출 (2026.12.22): https://www.dailysecu.com/news/articleView.html?idxno=210411

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
