# [Incident Record] mont-bell (몽벨) (outdoor online store, Japan)

> Summary: A cumulative 4.39 million customer information records, partial card numbers and expiry dates. Illegal access to the website; path under investigation.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1208-MONTBELL |
| Target | mont-bell (outdoor online store, Japan) |
| Category | Overseas |
| Occurred | 12.3 |
| Disclosed | 12.8 |
| Type | Data leak |
| Damage | A cumulative 4.39 million customer information records, partial card numbers and expiry dates |
| Cause | Illegal access to the website; path under investigation |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japanese outdoor brand mont-bell announced on December 8 that a cumulative total of about 4.39 million customer information records had leaked due to illegal access to its website (montbell.jp) [Official].
- It shut down the site and reported to the Personal Information Protection Commission [Official].

## 2. Attack Techniques

- On December 3 a third party took personal information registered on the website; the company recognized the unauthorized access on December 7 and announced it the next day. [Official] ([ScanNetSecurity, Unauthorized access to the "mont-bell website", leak of a cumulative approx. 4.39 million personal information records (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57032.html))
- The data includes name, address, phone, date of birth, email, customer number, login ID, encrypted password and point balance, plus, for those who entered card details on the payment screen, the first 2 and last 3–4 digits of the card and the expiry date. It covers members since October 2015 and the count includes duplicates. [Official] ([ScanNetSecurity, Unauthorized access to the "mont-bell website", leak of a cumulative approx. 4.39 million personal information records (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57032.html))
- Whether there was earlier unauthorized acquisition, the period and the intrusion path are under investigation. [Official] ([ScanNetSecurity, Unauthorized access to the "mont-bell website", leak of a cumulative approx. 4.39 million personal information records (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57032.html))
- After the incident, 'insufficient iCloud storage' phishing emails circulated, and the company urged caution. [Reported] ([ScanNetSecurity, Unauthorized access to the "mont-bell website", leak of a cumulative approx. 4.39 million personal information records (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/14/57032.html))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the web applications that reach the member DB and admin screen access paths.
- **Partial card information:** Switch to the payment processor's token method so payment screen inputs are not kept in the member DB.
- **Password reuse:** Since login IDs and passwords leaked together, strengthen detection of list-based attacks (credential stuffing).

## References

- ScanNetSecurity, Unauthorized access to the "mont-bell website", leak of a cumulative approx. 4.39 million personal information records (2026.12.14): https://scan.netsecurity.ne.jp/article/2026/12/14/57032.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
