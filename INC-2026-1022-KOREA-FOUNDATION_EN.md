# [Incident Record] Korea Foundation (한국국제교류재단) (Promotional Mail System)

> Summary: Possible leak of about 227,000 email records and 187,000 name records. External attack exploiting a security vulnerability in the promotional mail server.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1022-KOREA-FOUNDATION |
| Target | Korea Foundation (Promotional Mail System) |
| Category | Domestic |
| Occurred | 7.29 |
| Disclosed | 10.22 |
| Type | Web vulnerability |
| Damage | Possible leak of about 227,000 email records and 187,000 name records |
| Cause | External attack exploiting a security vulnerability in the promotional mail server |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 7.29: An external attack exploiting a security vulnerability hit the promotional mail sending server. [Reported]
- 10.19: The Foundation confirmed the breach and immediately cut off the server. [Reported]
- 10.22: It disclosed that about 227,000 email records, 187,000 name records and 5,500 phone numbers registered on the server may have been leaked, and that it had reported to and notified the PIPC. The full scope is under investigation. [Official]

## 2. Attack Techniques

- The mail system server holding promotional mail recipient information was hit by an external attack exploiting a security vulnerability. The vulnerability type was not disclosed. [Reported] ([Yonhap News (연합뉴스), Korea Foundation mail server holding over 220,000 personal information records hacked (2026.10.22)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1428309))
- It took about three months from the attack (7.29) to confirmation (10.19). [Reported] ([Yonhap News, Korea Foundation mail server holding over 220,000 personal information records hacked (2026.10.22)](https://www.koreancenter.or.kr/news/articleView.html?idxno=1428309))

## 3. Prevention Checkpoints

- **Bulk mail system:** Check the version and security patches of externally exposed mail sending solutions, and make the admin console reachable only from the internal network. (based on inferred path)
- **Detection:** Bring the sending server's web logs and DB query volume under monitoring to cut detection delays that run to three months.
- **Recipient DB:** Purge long-inactive addresses and unnecessary phone number fields to reduce the volume retained.

## References

- Yonhap News, Korea Foundation mail server holding over 220,000 personal information records hacked (2026.10.22): https://www.koreancenter.or.kr/news/articleView.html?idxno=1428309

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
