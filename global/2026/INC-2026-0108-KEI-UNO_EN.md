# [Incident Record] K.UNO (ケイ・ウノ) (Japan)

> Summary: Display anomaly on a jewelry company's site; part of the system may have been altered by an attack.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0108-KEI-UNO |
| Target | K.UNO (ケイ・ウノ) (Japan) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 1.8 |
| Type | Web defacement |
| Damage | Display anomaly on official site; part of the system possibly altered |
| Cause | Part of the site presumed altered by an external attack |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Japanese jewelry and watch company K.UNO reported a website display anomaly on January 8, announcing that part of its system may have been altered by an external attack [Official].

## 2. Attack Techniques

- A display anomaly occurred on the website, and the company said part of the system may have been altered by an unauthorized attack. [Official] ([ScanNetSecurity, January 2026 data leak incidents: articles by cause: unauthorized access (2026.1)](https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9))
- The intrusion method and vulnerability type are undisclosed. Where we looked: ScanNetSecurity January unauthorized access list.

## 3. Prevention Checkpoints

- **Web integrity:** Monitor changes to site source and configuration files and alert on unauthorized modifications immediately. (based on inferred path)
- **Admin screens:** Restrict CMS and admin screens to company IPs and put two-step authentication on admin accounts. (based on inferred path)

## References

- ScanNetSecurity, January 2026 data leak incidents: articles by cause: unauthorized access (2026.1): https://scan.netsecurity.ne.jp/special/3359/202601/%E6%83%85%E5%A0%B1%E6%BC%8F%E3%81%88%E3%81%84%E4%BA%8B%E6%95%85%E3%80%80%E5%8E%9F%E5%9B%A0%E5%88%A5%E3%80%80%E8%A8%98%E4%BA%8B%E4%B8%80%E8%A6%A7%EF%BC%9A%E4%B8%8D%E6%AD%A3%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
