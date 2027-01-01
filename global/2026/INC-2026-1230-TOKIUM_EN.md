# [Incident Record] TOKIUM (invoice intake SaaS, Japan)

> Summary: About 470,000 invoice sender records (estimate) and 5,703 receiving companies. Access control flaw let outsiders list other companies' partners.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1230-TOKIUM |
| Target | TOKIUM (invoice intake SaaS, Japan) |
| Category | Overseas |
| Occurred | 9.16 |
| Disclosed | 12.30 |
| Type | Data leak |
| Damage | About 470,000 invoice sender records (estimate) and 5,703 receiving companies |
| Cause | Access control flaw let outsiders list other companies' partners |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-31 |

## 1. Incident Overview

- 12.20: An outsider created an account, logged in and took a company list it should not see. It was blocked and fixed that day. [Reported]
- Past logs showed that about 470,000 records left on 9.16 through the same flaw. It took three months to notice. [Reported]
- Invoice contents, phone numbers and logins are not included. It was disclosed on 12.30. [Reported]

## 2. Attack Techniques

- The invoice upload site lacked a proper access check. [Reported] ([Business+IT, TOKIUM leaks about 470,000 partner records (2026.12.30)](https://www.sbbit.jp/article/cont1/189800))
- Where we looked: Business+IT, two Japanese tracking sites.

## 3. Prevention Checkpoints

- **Tenant separation:** On every request, check on the server that the login company owns the data.
- **Log review:** After a fix, review logs back to the day the flaw appeared. That is how the September leak was found.
- **Partners:** Beware of fake invoices and account change requests.

## References

- Business+IT, TOKIUM leaks about 470,000 partner records (2026.12.30): https://www.sbbit.jp/article/cont1/189800

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
