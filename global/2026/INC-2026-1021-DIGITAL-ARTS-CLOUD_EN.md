# [Incident Record] Digital Arts (i-FILTER and m-FILTER cloud security services, Japan)

> Summary: Customer logs and settings possibly viewed; a health ministry project affected. Stolen cloud operations credentials used to enter the operating environment.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1021-DIGITAL-ARTS-CLOUD |
| Target | Digital Arts (i-FILTER and m-FILTER cloud security services, Japan) |
| Category | Overseas |
| Occurred | around 2025.7, detected 2026.10.9 |
| Disclosed | 10.21 |
| Type | Supply chain |
| Damage | Customer logs and settings possibly viewed; a health ministry project affected |
| Cause | Stolen cloud operations credentials used to enter the operating environment |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Digital Arts found unauthorized access to its cloud operating and internal environments on October 9 during an AI-assisted review and announced it on October 21. Traces go back to around July 2025. [Official]
- Six services including i-FILTER@Cloud, m-FILTER@Cloud, m-FILTER MailAdviser and FINAL CODE@Cloud are affected. Products installed at customer sites are not. [Reported]
- The National Consumer Affairs Center said 11,844 related email addresses may have been viewed. A health ministry career counselling project run by Pasona said the same of job card cloud URLs and file passwords for 285 people. No actual removal of data has been confirmed. [Official]

## 2. Attack Techniques

- The attacker obtained credentials used to run the cloud services and entered the operating environment with them. How they were obtained is not disclosed. [Official] ([Digital Arts, findings on unauthorized access to its cloud services (2026.12)](https://www.daj.jp/webtopics/1367/))
- The company stopped suspicious programs and replaced the credentials and server authentication keys. [Official] ([Digital Arts, findings on unauthorized access to its cloud services (2026.12)](https://www.daj.jp/webtopics/1367/))
- Earlier inspections had missed the signs of intrusion. [Reported] ([ScanNetSecurity, AI-assisted inspection finds unauthorized access to Digital Arts cloud operations (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/02/56649.html))
- Where we looked: Digital Arts notice, ScanNetSecurity, health ministry and National Consumer Affairs Center notices.

## 3. Prevention Checkpoints

- **Protect operations credentials:** Move cloud operations accounts to phishing-resistant MFA and short-lived keys, and limit where they can log in from.
- **Hunt for long-term access:** Signs were missed for over a year, so regularly compare programs and admin logins on operations servers with a baseline.
- **Passwords left in mail tools:** Do not send file links and passwords through the same mail path, and keep share links short-lived.

## References

- Digital Arts, findings on unauthorized access to its cloud services (2026.12.01): https://www.daj.jp/webtopics/1367/
- ScanNetSecurity, AI-assisted inspection finds unauthorized access to Digital Arts cloud operations (2026.11.02): https://scan.netsecurity.ne.jp/article/2026/11/02/56649.html
- Ministry of Health, Labour and Welfare, notice on a tool used by contractor Pasona (2026.12.23): https://www.mhlw.go.jp/stf/newpage_78189.html
- National Consumer Affairs Center, follow-up notice on the Digital Arts breach (PDF) (2026.12.17): https://www.kokusen.go.jp/hello/pdf/da-20261217.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
