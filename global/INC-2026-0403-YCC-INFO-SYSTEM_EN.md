# [Incident Record] YCC Information System (YCC정보시스템) (outsourced processor for local governments, Japan)

> Summary: Ransomware at an IT outsourced processor for local governments; concern over leak of about 500,000 Yamagata City records and more. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0403-YCC-INFO-SYSTEM |
| Target | YCC Information System (outsourced processor for local governments, Japan) |
| Category | Overseas |
| Occurred | 4.2 |
| Disclosed | 4.3 |
| Type | Ransomware |
| Damage | Concern over leak of entrusted personal data, including about 500,000 Yamagata City records |
| Cause | Ransomware on file server; intrusion path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The file server of YCC Information System, an IT outsourced processor for local governments in the Yamagata area, was hit by ransomware, raising the possibility of personal data leaks for client organizations including Yamagata Prefecture, Yamagata City and Satte City in Saitama Prefecture [Official/Reported].

## 2. Attack Techniques

- Unauthorized access to the file server was confirmed early on April 2 and announced on April 3. [Official] ([ScanNetSecurity, YCC Information System server unauthorized access notice (2026.4.21)](https://scan.netsecurity.ne.jp/article/2026/04/21/55106.html))
- On April 6 the company said it was a ransomware attack, and on April 7 it identified the variant but did not disclose the name. [Official] ([ScanNetSecurity, YCC Information System ransomware 4th update: possibility of some data leak cannot be ruled out (2026.4.23)](https://scan.netsecurity.ne.jp/article/2026/04/23/55128.html))
- In its 4th update on April 14, it said the possibility of some data leaking could not be ruled out. [Official] ([ScanNetSecurity, YCC Information System ransomware 4th update: possibility of some data leak cannot be ruled out (2026.4.23)](https://scan.netsecurity.ne.jp/article/2026/04/23/55128.html))
- Among entrusted data, about 26,800 Yamagata Prefecture records (staff, nurses, etc.) and about 500,000 Yamagata City records (including a health information system) fell within the affected scope. [Reported] ([INTERNET Watch, YCC Information System ransomware attack raises concern over leak of personal data entrusted by local governments (2026.4.20)](https://internet.watch.impress.co.jp/docs/news/2102758.html))
- Satte City in Saitama Prefecture also announced unauthorized access to the National Health Insurance high-cost medical expense system provided by YCC. [Reported] ([ScanNetSecurity, April 2026 ransomware article list (2026.4)](https://scan.netsecurity.ne.jp/special/3308/202604/%E3%83%A9%E3%83%B3%E3%82%B5%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2))
- The intrusion method and vulnerability type are undisclosed
- Where we looked: ScanNetSecurity, INTERNET Watch reports

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing external access paths to the file server holding entrusted data and the patch status of VPN devices.
- **Entrusted data:** The processor separates data by client organization and deletes originals once processing is done.
- **Contracting organizations:** Put backup and incident notification deadlines into outsourcing contracts and verify compliance.

## References

- ScanNetSecurity, YCC Information System server unauthorized access notice (2026.4.21): https://scan.netsecurity.ne.jp/article/2026/04/21/55106.html
- ScanNetSecurity, YCC Information System ransomware 4th update: possibility of some data leak cannot be ruled out (2026.4.23): https://scan.netsecurity.ne.jp/article/2026/04/23/55128.html
- INTERNET Watch, YCC Information System ransomware attack raises concern over leak of personal data entrusted by local governments (2026.4.20): https://internet.watch.impress.co.jp/docs/news/2102758.html
- ScanNetSecurity, April 2026 ransomware article list (2026.4): https://scan.netsecurity.ne.jp/special/3308/202604/%E3%83%A9%E3%83%B3%E3%82%B5%E3%83%A0%E3%82%A6%E3%82%A7%E3%82%A2

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
