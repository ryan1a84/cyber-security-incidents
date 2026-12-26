# [Incident Record] Valor Holdings (Tokai-area supermarket group, Japan)

> Summary: 140,536 employee records; older data incl. salary accounts, pension numbers, family. Admin credentials stolen from a contractor used to enter the cloud environment.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1214-VALOR-HOLDINGS |
| Target | Valor Holdings (Tokai-area supermarket group, Japan) |
| Category | Overseas |
| Occurred | 12.8 |
| Disclosed | 12.14 |
| Type | Data leak |
| Damage | 140,536 employee records; older data incl. salary accounts, pension numbers, family |
| Cause | Admin credentials stolen from a contractor used to enter the cloud environment |
| Impact Scale | Large |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- The group's cloud environment was accessed from early morning to about 22:00 on December 8. After an alert from a contractor it closed the route around 10:00 on December 9 and announced it on December 14. [Official]
- 140,536 records on current and former employees leaked: 54,211 current staff, 33,916 who left in 2022-2026 and 52,409 from September 2015 or earlier. [Official]
- The 2015 data also contains salary details, payroll accounts, employment insurance, health insurance and pension numbers, and family members' names and birth dates. [Official]

## 2. Attack Techniques

- The attacker first breached the contractor's environment and stole the administrator credentials used to access Valor's cloud. [Official] ([Valor Holdings notice (PDF) (2026.12)](https://valorholdings.co.jp/wp-content/uploads/2026/12/news20261214hd.pdf))
- With those credentials the attacker entered the cloud and took employee data. [Official] ([Valor Holdings notice (PDF) (2026.12)](https://valorholdings.co.jp/wp-content/uploads/2026/12/news20261214hd.pdf))
- Where we looked: Valor Holdings notice, NHK.

## 3. Prevention Checkpoints

- **Vendor admin accounts:** Open contractor admin accounts only for the job, with multi-factor authentication and IP limits.
- **Delete decade-old HR data:** Take unused HR data out of the live cloud and delete it when retention ends.
- **Watch admin activity:** Receive your own alerts on admin activity such as bulk downloads at night, not only the vendor's.

## References

- Valor Holdings notice (PDF) (2026.12.14): https://valorholdings.co.jp/wp-content/uploads/2026/12/news20261214hd.pdf
- NHK, Valor Holdings breach leaks over 140,000 employee records (2026.12.15): https://news.web.nhk/newsweb/na/nd-20261215de92079

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
