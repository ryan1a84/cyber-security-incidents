# [Incident Record] BGF Networks (BGF네트웍스) (CU Parcel)

> Summary: Scale undisclosed; IDs, encrypted passwords, CI, addresses, etc. Unauthorized external access via a web vulnerability (specific vulnerability undisclosed).

| Field | Value |
|---|---|
| Incident ID | INC-2026-0605-CU-POST |
| Target | BGF Networks (CU Parcel) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 6.5 |
| Type | Web service intrusion |
| Damage | Scale undisclosed; IDs, encrypted passwords, CI, addresses, etc. |
| Cause | Unauthorized external access via a web vulnerability (specific vulnerability undisclosed) |
| Impact Scale | Medium |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Unauthorized external access via a web vulnerability (specific vulnerability undisclosed)
- 6.4 Hacking detected around 3:30 p.m. [Official]
- 6.5 Notice on the CU POST website; reported to the PIPC and KISA [Official]
- Attack IP blocked; said passwords were one-way encrypted [Official]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: re-checked the text of existing sources SBS Biz and Digital Daily (web vulnerability type not stated); search: CU 택배 BGF네트웍스 해킹 웹 취약점 개인정보위 과징금; search: CU POST 해킹 경찰 수사 결과 OR 원인 OR 취약점 BGF; Digital Times 6.6 (attack method not stated); Money Today 6.12 (only states that a police preliminary investigation began); News1 6.8 National Office of Investigation begins preliminary investigation (only states tracking of suspects)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking externally exposed web vulnerabilities on the CU POST website.
- **Linked information (CI) retention:** Reassess whether CI needs to remain stored in the parcel member DB.

## References

- SBS Biz, 'CU Parcel' personal data leak… reported to PIPC and KISA (2026.6.6): https://biz.sbs.co.kr/amp/article/20000314862
- Digital Daily (디지털데일리), CU Parcel suffers personal data leak… retail industry becomes hacker target (2026.6.6): https://www.ddaily.co.kr/page/view/2026060613132909130

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
