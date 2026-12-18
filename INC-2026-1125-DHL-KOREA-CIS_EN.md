# [Incident Record] DHL Korea (DHL코리아) (HQ training management system CIS portal)

> Summary: Names, employee numbers, user IDs, work emails, etc. of 1,031 Korean employees. Unauthorized third-party access to the operational DB of the HQ training management system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1125-DHL-KOREA-CIS |
| Target | DHL Korea (HQ training management system CIS portal) |
| Category | Domestic |
| Occurred | 11.6 |
| Disclosed | 11.25 |
| Type | Unauthorized DB access |
| Damage | Names, employee numbers, user IDs, work emails, etc. of 1,031 Korean employees |
| Cause | Unauthorized third-party access to the operational DB of the HQ training management system |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys (inferred) |
| Failed Control (practitioner view) | Accounts/keys/sessions (inferred) |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.6: On 11.6 and 11.9~10, an unauthorized third party accessed the DB of the training management system (CIS portal) run by DHL Information Services. [Reported]
- 11.25: DHL Korea reported to the PIPC, and on 11.26 notified employees by text message and apologized. [Reported]
- 12.10: DHL Group announced it was investigating unauthorized access and downloads using 2 internal user accounts, but did not say whether it was the same incident. [Official]

## 2. Attack Techniques

- An unauthorized third party accessed the operational DB of the HQ training management system (CIS portal) and took names, employee numbers, user IDs, work emails, titles, grades, organizations and work locations of 1,031 Korean employees. [Reported] ([Yonhap News (연합뉴스) (republished by Supple), DHL Korea employee personal data leaked repeatedly… at least 1,031 (2026.12.7)](https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a))
- DHL HQ was reported to have disabled the compromised accounts and reset passwords. [Reported] ([Yonhap News (republished by Supple), DHL Korea employee personal data leaked repeatedly… at least 1,031 (2026.12.7)](https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a))
- DHL Group said 2 internal user accounts were used to access and download internal information, but did not name the system. [Official] ([DHL, Statement regarding an unauthorized third party data access (2026.12.10)](https://www.dhl.com/kr-ko/home/important-information/2026/statement-regarding-an-unauthorized-third-party-data-access.html))

## 3. Prevention Checkpoints

- **HQ IT:** Apply multi-factor authentication to internal portal accounts and block use of compromised accounts. (based on inferred path)
- **Security monitoring:** Detect bulk DB lookups and abnormal access hours on ancillary systems such as training management.
- **Reducing damage:** Issue a notice to employees warning of targeted phishing following the leak of work emails and employee numbers.

## References

- Yonhap News (republished by Supple), DHL Korea employee personal data leaked repeatedly… at least 1,031 (2026.12.7): https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a
- DHL, Statement regarding an unauthorized third party data access (2026.12.10): https://www.dhl.com/kr-ko/home/important-information/2026/statement-regarding-an-unauthorized-third-party-data-access.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
