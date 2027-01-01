# [Incident Record] Fukoku Life (후코쿠생명) (customer My Page, Japan)

> Summary: About 520,000 customers, possibly including bank account data. Bulk illegal access to customer My Page, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1202-FUKOKU-LIFE |
| Target | Fukoku Life (customer My Page, Japan) |
| Category | Overseas |
| Occurred | Detected 12.1 |
| Disclosed | 12.2 |
| Type | Data leak |
| Damage | About 520,000 customers, possibly including bank account data |
| Cause | Bulk illegal access to customer My Page, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japan's Fukoku Life announced on December 2 that data of about 520,000 people may have been leaked through illegal access to the customer My Page [Official].
- Since the leak is at the 'possible' stage, the impact scale was lowered one level and classified as Medium.

## 2. Attack Techniques

- On December 1 it detected unusually heavy access to the customer My Page, investigated, and confirmed illegal access by a third party. [Official] ([ScanNetSecurity, Unauthorized access to "Fukoku Life Customer My Page", customer data of about 520,000 people may have been leaked (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/08/56991.html))
- Policyholders' and insured persons' names, dates of birth, gender, addresses, phone numbers and policy numbers, and for bank transfer contracts even bank account data, may have been leaked. [Official] ([ScanNetSecurity, Unauthorized access to "Fukoku Life Customer My Page", customer data of about 520,000 people may have been leaked (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/08/56991.html))
- The intrusion method, such as whether it was a list-based attack or vulnerability exploitation, is undisclosed. Where we looked: ScanNetSecurity (quoting the company announcement). [Reported] ([ScanNetSecurity, Unauthorized access to "Fukoku Life Customer My Page", customer data of about 520,000 people may have been leaked (2026.12)](https://scan.netsecurity.ne.jp/article/2026/12/08/56991.html))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Group My Page login attempts and query volume per account/IP to detect bulk access.
- **Bank account data:** Mask bank account numbers and policy numbers on My Page screens.

## References

- ScanNetSecurity, Unauthorized access to "Fukoku Life Customer My Page", customer data of about 520,000 people may have been leaked (2026.12.8): https://scan.netsecurity.ne.jp/article/2026/12/08/56991.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
