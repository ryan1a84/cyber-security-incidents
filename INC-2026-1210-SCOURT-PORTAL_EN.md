# [Incident Record] National Court Administration (법원행정처) (judicial information disclosure portal, case law search)

> Summary: 21 non-public court rulings, names of 29 people and the sentencing record of 1. Non-public rulings viewed through an abnormal bypass path in the case law search service.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-SCOURT-PORTAL |
| Target | National Court Administration (judicial information disclosure portal, case law search) |
| Category | Domestic |
| Occurred | 12.7 |
| Disclosed | 12.10 |
| Type | Viewing via access control bypass |
| Damage | 21 non-public court rulings, names of 29 people and the sentencing record of 1 |
| Cause | Non-public rulings viewed through an abnormal bypass path in the case law search service |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 12.7: Around 3:57 p.m., it was confirmed that non-public rulings had been viewed through an abnormal bypass path in the case law search service. [Official]
- 12.10: A notice said 21 Supreme Court rulings handed down between 2025.1.9 and 2026.6.25 (names of 29 people, sentencing record of 1) had leaked. [Official]
- 12.10: Emergency measures prevented further leaks, and the viewer was contacted and deletion of the material confirmed. [Official]

## 2. Attack Techniques

- The court said only that non-public rulings were viewed through an "abnormal bypass path" in the case law search service and did not disclose the bypass method. [Official] ([Supreme Court (대법원), Notice regarding personal data leak (2026.12.10)](https://www.scourt.go.kr/portal/news/NewsViewAction.work?pageIndex=1&searchWord=&searchOption=&gubun=3&seqnum=2921))

## 3. Prevention Checkpoints

- **Case law search:** Make every path for non-public rulings, including search, detail view and download, check disclosure status on the server side. (based on inferred path)
- **Detection:** Log lookup attempts on non-public ruling IDs separately and alert on them.

## References

- Supreme Court, Notice regarding personal data leak (2026.12.10): https://www.scourt.go.kr/portal/news/NewsViewAction.work?pageIndex=1&searchWord=&searchOption=&gubun=3&seqnum=2921

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
