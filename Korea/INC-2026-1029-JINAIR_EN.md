# [Incident Record] Jin Air (진에어)

> Summary: 1,454 members; names, dates of birth, nationality, contact details, etc. Abnormal external attack on the member information lookup API.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-JINAIR |
| Target | Jin Air |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.29 |
| Type | Missing API authorization check (inferred) |
| Damage | 1,454 members; names, dates of birth, nationality, contact details, etc. |
| Cause | Abnormal external attack on the member information lookup API |
| Impact Scale | Small |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abnormal external attack on the member information lookup API
- 10.28 Attack confirmed, then attack IPs blocked [Reported]
- Systems on the attack path fully blocked and deleted; reported to the PIPC [Official]
- Passwords, financial and payment data not leaked; 24-hour emergency monitoring [Official]

## 2. Attack Techniques

- Even member ID numbers and last login times were extracted via the lookup API. [Reported] ([Herald Corporation (헤럴드경제) (English), Jin Air member data leaked (2026.10.29)](https://biz.heraldcorp.com/article/10919687))
- The notice only said there were 'signs of abnormal external access to internal systems'. [Official] ([NEWNEEK (뉴닉), Jin Air hacking leaks data of 1,454 members (2026.10)](https://newneek.co/@newneek/article/48253))
- It is the third incident at a Hanjin-affiliated airline, following Korean Air and Asiana. [Reported] ([NEWNEEK, Jin Air hacking leaks data of 1,454 members (2026.10)](https://newneek.co/@newneek/article/48253))

## 3. Prevention Checkpoints

- **Member lookup API:** Check on the server that the requester matches the member ID number being looked up. (based on inferred path)
- **Call volume:** Alert on spikes in member lookup API calls per IP/token.
- **Response fields:** Remove unused values such as last login time from lookup API responses.

## References

- Kyunghyang Shinmun (경향신문), Jin Air leaks personal data of 1,454 members in hacking attack (2026.10.29): https://khan.co.kr/article/202610291909001
- Herald Corporation (English), Jin Air member data leaked (2026.10.29): https://biz.heraldcorp.com/article/10919687
- NEWNEEK, Jin Air hacking leaks data of 1,454 members (2026.10): https://newneek.co/@newneek/article/48253

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
