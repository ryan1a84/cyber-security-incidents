# [Incident Record] i-Scream Media (아이스크림미디어) (education platform i-Scream S)

> Summary: About 450,000 teacher member records, including names, contacts and schools. Inadequate access control and authentication on the admin page; 460,000 lookups in 8 hours.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1210-ICECREAM-MEDIA |
| Target | i-Scream Media (education platform i-Scream S) |
| Category | Domestic |
| Occurred | 2025.6 |
| Disclosed | 12.10 |
| Type | Unauthorized admin page access |
| Damage | About 450,000 teacher member records, including names, contacts and schools |
| Cause | Inadequate access control and authentication on the admin page; 460,000 lookups in 8 hours |
| Impact Scale | Large |
| Attack Cost | Low (inferred) |
| Initial Access Path (attacker view) | Direct web/API attack |
| Failed Control (practitioner view) | Authentication/authorization |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 2025.6: The attacker accessed the 'i-Scream S' admin page 460,000 times over about 8 hours and took member information. The company saw the abnormal access in monitoring but did not respond properly. [Reported]
- March: The company only learned of the leak after being notified by KISA. Initially it estimated about 200,000 records. [Reported]
- 12.9: Based on a forensic investigation, the PIPC found that the leak had grown to about 450,000 records (ID, name, date of birth, email, mobile phone, school, grade and class taught, etc.) and resolved a penalty surcharge of 1.722 billion KRW along with corrective and publication orders (announced 12.10). [Reported]

## 2. Attack Techniques

- The attacker accessed the 'i-Scream S' admin page 460,000 times over about 8 hours and took member information. [Reported] ([Dailysecu (데일리시큐), i-Scream Media hack leaks 450,000 personal information records… penalty surcharge of 1.722 billion KRW (2026.12.10)](https://www.dailysecu.com/news/articleView.html?idxno=210127))
- The PIPC found that access control and the application of secure authentication on the admin page were inadequate. [Reported] ([Dailysecu, i-Scream Media hack leaks 450,000 personal information records… penalty surcharge of 1.722 billion KRW (2026.12.10)](https://www.dailysecu.com/news/articleView.html?idxno=210127))
- The company did not respond appropriately even after seeing abnormal access during monitoring, and learned of the leak through a KISA notification. [Reported] ([Dailysecu, i-Scream Media hack leaks 450,000 personal information records… penalty surcharge of 1.722 billion KRW (2026.12.10)](https://www.dailysecu.com/news/articleView.html?idxno=210127))

## 3. Prevention Checkpoints

- **Admin page:** Block external access with IP restrictions or a VPN and apply multi-factor authentication (MFA).
- **Detection:** Automatically block bulk lookups in short periods, and have a procedure to block and investigate immediately when a monitoring alert fires.
- **Limiting damage:** Reduce the member fields and number of records viewable at once on the admin screen and limit bulk downloads.

## References

- Dailysecu, i-Scream Media hack leaks 450,000 personal information records… penalty surcharge of 1.722 billion KRW (2026.12.10): https://www.dailysecu.com/news/articleView.html?idxno=210127

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
