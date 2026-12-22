# [Incident Record] Haevichi Hotels & Resorts (해비치호텔앤드리조트) (business system)

> Summary: Members' names, gender, dates of birth, addresses and member ID numbers could be viewed; scale undisclosed. Illegal access by an outsider exploiting a security vulnerability in a business system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-HAEVICHI |
| Target | Haevichi Hotels & Resorts (business system) |
| Category | Domestic |
| Occurred | 12.1 |
| Disclosed | 12.7 |
| Type | System vulnerability exploitation |
| Damage | Members' names, gender, dates of birth, addresses and member ID numbers could be viewed; scale undisclosed |
| Cause | Illegal access by an outsider exploiting a security vulnerability in a business system |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Patching (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.1: An outsider illegally accessed a business system by exploiting a security vulnerability, putting members' personal data in a viewable state. [Reported]
- 12.7: The company said no exfiltration had been confirmed and announced that it isolated the affected server, changed system account credentials and reported to the relevant authorities. [Reported]

## 2. Attack Techniques

- An outsider illegally accessed the business system by exploiting a security vulnerability; the vulnerability type was not disclosed. [Reported] ([Yonhap News (연합뉴스) (reprinted by Supple), Haevichi Hotels & Resorts hacked… names, addresses and member numbers exposed (2026.12.7)](https://supple.kr/news/cmxcl2euktcuqdgw0mk5dwmsx))
- The company isolated the affected server from the network and changed system account credentials. [Reported] ([Yonhap News (reprinted by Supple), Haevichi Hotels & Resorts hacked… names, addresses and member numbers exposed (2026.12.7)](https://supple.kr/news/cmxcl2euktcuqdgw0mk5dwmsx))

## 3. Prevention Checkpoints

- **Business system operations:** Check whether known vulnerabilities in externally reachable business systems are patched, and their exposure scope. (based on inferred path)
- **Security monitoring:** Add bulk queries of member data in business systems to detection rules.
- **Damage reduction:** Split permissions so that only roles that need them can view members' addresses, dates of birth and the like in business systems.

## References

- Yonhap News (reprinted by Supple), Haevichi Hotels & Resorts hacked… names, addresses and member numbers exposed (2026.12.7): https://supple.kr/news/cmxcl2euktcuqdgw0mk5dwmsx

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
