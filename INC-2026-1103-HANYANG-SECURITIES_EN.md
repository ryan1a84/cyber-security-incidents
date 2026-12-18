# [Incident Record] Hanyang Securities (한양증권)

> Summary: 31 records (15 customers, 2 employees, 14 general), including 3 resident registration numbers. A DaouOffice access-control vulnerability exploited before a patch.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1103-HANYANG-SECURITIES |
| Target | Hanyang Securities |
| Category | Domestic |
| Occurred | 10.29 |
| Disclosed | 11.3 |
| Type | External groupware compromise |
| Damage | 31 records (15 customers, 2 employees, 14 general), including 3 resident registration numbers |
| Cause | A DaouOffice access-control vulnerability exploited before a patch |
| Impact Scale | Large |
| Attack Cost | High (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- A DaouOffice access-control vulnerability (3.6.8.5 and earlier) exploited before a patch [Reported]
- 10.29: personal data leak through abnormal access to external groupware confirmed [Official]
- The 3 resident registration numbers leaked from attachments in the system such as property register certificates [Reported]
- External access blocked, emergency security patch with the supplier, reported to authorities [Official]
- Damage at Bithumb and Flybit through the same supplier's groupware was also reported, but there is no official confirmation that it was the same vulnerability or the same attacker [Reported].

## 2. Attack Techniques

- On October 30, KISA announced an insufficient access control vulnerability in DaouOffice 3.6.8.5 and earlier. [Reported] ([iThome, DaouOffice reportedly hit by zero-day vulnerability attack (2026.11.16)](https://www.ithome.com.tw/news/180522))
- Hanyang Securities confirmed this insufficient access control vulnerability was the direct cause of the incident. [Reported] ([iThome, DaouOffice reportedly hit by zero-day vulnerability attack (2026.11.16)](https://www.ithome.com.tw/news/180522))
- Industry sources said both Hanyang Securities and Bithumb were attacked before the patch was released (zero-day). [Reported] ([iThome, DaouOffice reportedly hit by zero-day vulnerability attack (2026.11.16)](https://www.ithome.com.tw/news/180522))
- Daou Tech (다우기술) issued a security notice on November 2 and rolled out patches in stages. [Reported] ([iThome, DaouOffice reportedly hit by zero-day vulnerability attack (2026.11.16)](https://www.ithome.com.tw/news/180522))
- Daou Tech explained that the Flybit case was not the vulnerability but a password-guessing attack on a shared account. [Reported] ([iThome, DaouOffice reportedly hit by zero-day vulnerability attack (2026.11.16)](https://www.ithome.com.tw/news/180522))
- Classification change (2026-12-15): Failed control Patching (inferred) → Authentication/authorization; Attack cost Medium (inferred) → High (inferred)

## 3. Prevention Checkpoints

- **Groupware version:** Check whether DaouOffice 3.6.8.5 or earlier remains, and patch it.
- **External groupware:** Move DaouOffice behind the internal network or VPN to remove external exposure.
- **Attached documents:** Mask resident registration numbers in property register certificates uploaded to groupware before storing.

## References

- Byline Network (바이라인네트워크), Hanyang Securities leaks personal data through abnormal access to external groupware (2026.11.3): https://byline.network/2026/11/1103-3/
- Green Economy Newspaper (녹색경제신문), Hanyang Securities also leaks 31 personal data records (2026.11.3): https://www.greened.kr/news/articleViewAmp.html?idxno=353712
- iThome, DaouOffice reportedly hit by zero-day vulnerability attack (2026.11.16): https://www.ithome.com.tw/news/180522

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
