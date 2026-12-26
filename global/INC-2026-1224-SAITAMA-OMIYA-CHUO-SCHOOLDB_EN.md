# [Incident Record] Saitama Prefecture Board of Education (SchoolDB at Omiya Chuo High School, Japan)

> Summary: 35,635 students and 122 staff possibly leaked, incl. grades. Unauthorized access to vendor-run school system, method undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-SAITAMA-OMIYA-CHUO-SCHOOLDB |
| Target | Saitama Prefecture Board of Education (SchoolDB at Omiya Chuo High School, Japan) |
| Category | Overseas |
| Occurred | 12.16 reported by vendor |
| Disclosed | 12.24 |
| Type | Data leak |
| Damage | 35,635 students and 122 staff possibly leaked, incl. grades |
| Cause | Unauthorized access to vendor-run school system, method undisclosed |
| Impact Scale | Medium |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-27 |

## 1. Incident Overview

- Saitama Prefecture announced on December 24 that personal data may have leaked from SchoolDB, a school administration system by Next Brain used for the correspondence course at the prefectural Omiya Chuo High School. [Official]
- It covers 35,635 students enrolled since fiscal 2019 and 122 staff. Student data includes name, birth date, address, phone, course and grade records and guardian details, and staff data includes login IDs and passwords. [Official]
- The vendor told the prefecture of the access on December 16 and of the possible leak on the 19th. No misuse has been confirmed. [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed. [Official] ([Saitama Prefecture, possible leak of personal data from school administration system (2026.12)](https://www.pref.saitama.lg.jp/f2208/news/page/news2026122401.html))
- Where we looked: Saitama Prefecture announcement.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Before the cause is known, reset all staff passwords and change them on any other work system where they were reused.
- **Graduate records:** Keep only legally required graduate records, outside the vendor system, and delete the rest.
- **Vendor deadlines:** Set contract deadlines for breach notice and scope reporting.

## References

- Saitama Prefecture, possible leak of personal data from school administration system (2026.12.24): https://www.pref.saitama.lg.jp/f2208/news/page/news2026122401.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
