# [Incident Record] KDDI mail system for ISPs (@nifty, BIGLOBE, J:COM, etc., Japan)

> Summary: Up to 14.22 million email addresses and passwords. Exploitation of a vulnerability in third-party software within the mail system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0623-KDDI-ISP-MAIL |
| Target | KDDI mail system for ISPs (@nifty, BIGLOBE, J:COM, etc., Japan) |
| Category | Overseas |
| Occurred | 6.17 |
| Disclosed | 6.23 |
| Type | Data leak |
| Damage | Up to 14.22 million email addresses and passwords |
| Cause | Exploitation of a vulnerability in third-party software within the mail system |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The mail system KDDI provides to multiple ISPs was breached, and up to 14.22 million email addresses and passwords may have leaked [Official].
- It is a chain incident in which subscribers of several ISPs, including @nifty, BIGLOBE and J:COM, were affected at once [Official].
- Credentials of cancelled and long-unused accounts were still retained [Official].

## 2. Attack Techniques

- The company confirmed unauthorized access on June 17 and applied countermeasures to the system the same day, notified ISPs in turn, and disclosed it on June 23. [Official] ([Impress Watch, KDDI announces unauthorized access to mail system for ISPs (2026.6)](https://www.watch.impress.co.jp/docs/news/2119358.html))
- A vulnerability in third-party software used in the system was targeted; the software name was not disclosed. [Official] ([Impress Watch, KDDI announces unauthorized access to mail system for ISPs (2026.6)](https://www.watch.impress.co.jp/docs/news/2119358.html))
- Affected services include @nifty and BIGLOBE mail, J:COM NET, Pikara (STNet), Commufa (Chubu Telecommunications) and CPI rental server mail. [Official] ([Impress Watch, KDDI announces unauthorized access to mail system for ISPs (2026.6)](https://www.watch.impress.co.jp/docs/news/2119358.html))
- Up to 14.22 million email addresses and passwords, including those of cancelled and long-unused accounts, may have passed to a third party. [Official] ([ScanNetSecurity, Unauthorized access to KDDI mail system for ISPs, up to 14.22 million records possibly leaked (2026.6)](https://scan.netsecurity.ne.jp/article/2026/06/25/55573.html))
- How passwords were stored (whether hashed) was not disclosed. [Reported] ([Impress Watch, KDDI announces unauthorized access to mail system for ISPs (2026.6)](https://www.watch.impress.co.jp/docs/news/2119358.html))

## 3. Prevention Checkpoints

- **Outsourced mail platforms:** Obtain from the platform operator the list of commercial software in the mail system and its patch status, and verify it. (based on inferred path)
- **Password storage:** Keep mail passwords only as non-reversible hashes, and delete credentials of cancelled accounts.
- **Chain notification:** Align procedures so that ISPs using the platform can force password changes on the same day as a platform incident.

## References

- Impress Watch, KDDI announces unauthorized access to mail system for ISPs (2026.6.23): https://www.watch.impress.co.jp/docs/news/2119358.html
- ScanNetSecurity, Unauthorized access to KDDI mail system for ISPs, up to 14.22 million records possibly leaked (2026.6.25): https://scan.netsecurity.ne.jp/article/2026/06/25/55573.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
