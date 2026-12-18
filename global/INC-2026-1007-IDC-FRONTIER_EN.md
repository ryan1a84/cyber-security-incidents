# [Incident Record] IDC Frontier (cloud, Japan)

> Summary: Virtual servers of 495 customers stopped and encrypted. Vulnerability in an OSS component used for portal authentication → admin privileges over virtualization management stolen.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1007-IDC-FRONTIER |
| Target | IDC Frontier (cloud, Japan) |
| Category | Overseas |
| Occurred | 10.7 |
| Disclosed | 10.7 |
| Type | Ransomware |
| Damage | Virtual servers of 495 customers stopped and encrypted |
| Cause | Vulnerability in an OSS component used for portal authentication → admin privileges over virtualization management stolen |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Around 3:40 a.m. on October 7, an outage began in 4 zones of East Japan Region 1, and it was confirmed as ransomware the same day [Official].
- Virtual servers of 495 companies and local governments were stopped and encrypted. The company said restoring the existing environment would be difficult, and by October 20 confirmed backup recovery for 206 of them [Official].
- There were no signs of exfiltration from customer virtual servers; portal registration information of up to 71 customers (31 including personal data) was viewed [Official].

## 2. Attack Techniques

- The attacker exploited a vulnerability in an open source component used for IDCF Cloud portal authentication. [Official] ([@IT, The full picture of the IDCF ransomware attack that stopped virtual servers of 495 companies (2026.10.29)](https://atmarkit.itmedia.co.jp/ait/articles/2610/29/news044.html))
- Via the management console, the attacker obtained admin privileges over the virtualization platform and encrypted virtual servers. [Official] ([@IT, The full picture of the IDCF ransomware attack that stopped virtual servers of 495 companies (2026.10.29)](https://atmarkit.itmedia.co.jp/ait/articles/2610/29/news044.html))
- The company did not name the software. Apache CloudStack and others were mentioned, but this has not been confirmed. [Reported] ([@IT, The full picture of the IDCF ransomware attack that stopped virtual servers of 495 companies (2026.10.29)](https://atmarkit.itmedia.co.jp/ait/articles/2610/29/news044.html))

## 3. Prevention Checkpoints

- **Portal authentication components:** Inventory the open source components used for customer portal authentication and set patch deadlines. (based on inferred path)
- **Virtualization management:** Separate virtualization management privileges from the customer portal with different authentication.
- **Backup isolation:** Keep isolated backups that cannot be deleted even if admin privileges are taken.

## References

- @IT, The full picture of the IDCF ransomware attack that stopped virtual servers of 495 companies (2026.10.29): https://atmarkit.itmedia.co.jp/ait/articles/2610/29/news044.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5 · Appendix C
