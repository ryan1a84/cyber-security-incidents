# [Incident Record] MLIT Kosodate Eco Home Support Program Secretariat Server (Japan)

> Summary: A government housing subsidy program server was breached and malicious emails were sent from the secretariat's address. Path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0323-MLIT-KOSODATE-ECOHOME |
| Target | MLIT Kosodate Eco Home Support Program Secretariat Server (Japan) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 3.23 |
| Type | Unauthorized access |
| Damage | Malicious emails impersonating the secretariat's address sent to multiple recipients |
| Cause | Unauthorized access to the program server; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- The secretariat of Japan's Ministry of Land, Infrastructure, Transport and Tourism (MLIT) "Kosodate Eco Home Support Program" announced unauthorized access to the program server on March 23 [Official].
- It was confirmed that malicious emails impersonating the secretariat's email address were sent to multiple recipients [Official].

## 2. Attack Techniques

- It said a third party gained unauthorized access to the program server and suspicious emails were sent from the secretariat's address. [Official] ([ScanNetSecurity, MLIT Kosodate Eco Home Support Program server unauthorized access and malicious email sending (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/31/54940.html))
- The number of emails sent and the impact on personal data were not announced. [Reported] ([ScanNetSecurity, MLIT Kosodate Eco Home Support Program server unauthorized access and malicious email sending (2026.3)](https://scan.netsecurity.ne.jp/article/2026/03/31/54940.html))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: ScanNetSecurity report, March 2026 unauthorized access list.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the mail-sending accounts and admin console access paths of the outsourced program server.
- **Sender domain protection:** Enforce SPF, DKIM and DMARC and raise alerts on spikes in sending volume.

## References

- ScanNetSecurity, MLIT Kosodate Eco Home Support Program server unauthorized access and malicious email sending (2026.3.31): https://scan.netsecurity.ne.jp/article/2026/03/31/54940.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
