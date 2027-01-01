# [Incident Record] CAC Academic Support Navi (Japan)

> Summary: Unauthorized access to a university donation application cloud server, service halted. Possible leak, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0105-CAC-ACADEMIC-SUPPORT-NAVI |
| Target | CAC Academic Support Navi (Japan) |
| Category | Overseas |
| Occurred | 2025.12.25 |
| Disclosed | 1.5 |
| Type | Unauthorized access |
| Damage | University donation application cloud halted, possible leak |
| Cause | Abnormal behavior on service server, intrusion path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japanese IT company CAC announced on January 5 that there had been unauthorized access to the server of 'Academic Support Navi', a cloud service for web applications for university donations, and halted the service [Official]. In a second announcement on January 13, it said it regards the situation as one in which a leak of personal data may have occurred [Official].

## 2. Attack Techniques

- Suspicious behavior was confirmed on a server making up the service on December 25, 2025. [Official] ([ScanNetSecurity, Unauthorized access to donation web application cloud service "Academic Support Navi"; full picture expected to take some time (2026.1)](https://scan.netsecurity.ne.jp/article/2026/01/22/54457.html))
- The service was halted, and external connections to the server and communication out of it were blocked. [Official] ([ScanNetSecurity, Unauthorized access to donation web application cloud service "Academic Support Navi"; full picture expected to take some time (2026.1)](https://scan.netsecurity.ne.jp/article/2026/01/22/54457.html))
- In the second announcement on January 13, it said it regards it as 'a situation in which a leak of personal data may have occurred'. [Official] ([ScanNetSecurity, January 2026 data leak incidents by cause, article list: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))
- The intrusion method and vulnerability type are undisclosed. Where we looked: ScanNetSecurity January unauthorized access list and articles (citing CAC's 1st and 2nd announcements).

## 3. Prevention Checkpoints

- **Cause undisclosed:** Since this is SaaS used by many universities, start by reviewing the patch status and admin accounts of externally exposed servers.
- **Outbound communication monitoring:** Block outbound communication from servers by default and allow only exceptions, to catch exfiltration attempts early.

## References

- ScanNetSecurity, Unauthorized access to donation web application cloud service "Academic Support Navi"; full picture expected to take some time (2026.1): https://scan.netsecurity.ne.jp/article/2026/01/22/54457.html
- ScanNetSecurity, January 2026 data leak incidents by cause, article list: unauthorized access (2026.1): https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
