# [Incident Record] Japan Chamber of Commerce and Industry (online exam management system, Japan)

> Summary: Possible leak of information on up to about 980,000 examinees. Malicious file installed on exam management server; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1110-JCCI-NET-EXAM |
| Target | Japan Chamber of Commerce and Industry (online exam management system, Japan) |
| Category | Overseas |
| Occurred | Undisclosed (malicious file installation confirmed 11.1) |
| Disclosed | 11.10 |
| Type | Data leak |
| Damage | Possible leak of information on up to about 980,000 examinees |
| Cause | Malicious file installed on exam management server; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The Japan Chamber of Commerce and Industry announced unauthorized access to its online exam management system on November 10 [Official].
- Information on up to about 980,000 examinees may have leaked [Reported].

## 2. Attack Techniques

- It was confirmed that a malicious file was installed on the system on November 1, and unauthorized access was confirmed on November 4 through a report from the system management company. [Official] ([ScanNetSecurity, Unauthorized access to the Japan Chamber of Commerce and Industry online exam management system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/19/56837.html))
- It said a vulnerability patch was applied on the night of November 4, so a vulnerability may have been involved, but this is not confirmed. [Inferred] ([ScanNetSecurity, Unauthorized access to the Japan Chamber of Commerce and Industry online exam management system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/19/56837.html))
- The possibility of examinee information leaking was determined on November 9. [Official] ([ScanNetSecurity, Unauthorized access to the Japan Chamber of Commerce and Industry online exam management system (2026.11)](https://scan.netsecurity.ne.jp/article/2026/11/19/56837.html))

## 3. Prevention Checkpoints

- **External server patching:** Include externally hosted exam servers operated under outsourcing in the headquarters' patch schedule (based on inferred path).
- **Web shell detection:** Catch creation of new files in web directories with integrity monitoring.

## References

- ScanNetSecurity, Unauthorized access to the Japan Chamber of Commerce and Industry online exam management system (2026.11.19): https://scan.netsecurity.ne.jp/article/2026/11/19/56837.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
