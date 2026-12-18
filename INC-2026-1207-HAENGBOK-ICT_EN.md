# [Incident Record] Haengbok ICT (outsourced operator for Sejong Local Food)

> Summary: Scale undisclosed, including farms' settlement accounts. Unauthorized access to an outsourced member/producer management system.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-HAENGBOK-ICT |
| Target | Haengbok ICT (행복ICT) (outsourced operator for Sejong Local Food (세종로컬푸드)) |
| Category | Domestic |
| Occurred | 12.4 |
| Disclosed | 12.7 |
| Type | Supply chain (outsourced processor) |
| Damage | Scale undisclosed, including farms' settlement accounts |
| Cause | Unauthorized access to an outsourced member/producer management system |
| Impact Scale | Small |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Unauthorized access to the outsourced member/producer management system, path undisclosed
- 12.4 signs of leak; 12.7 first notice of possibility; 12.8 21:00 actual leak confirmed [Reported]
- Discovered during an inspection prompted by an external security monitoring agency's notification; 12.11 official leak notice [Official]
- Farm representatives' and staff contact numbers, business registration numbers and settlement accounts leaked. Other regions' local food systems run by Haengbok ICT also need checking [Inferred]

### Downstream/chain impact and follow-up notices

- 12.7: In an apology, Haengbok ICT said members' addresses and dates of birth, producers' settlement accounts and admin account data of Gimpo Local Food (김포로컬푸드), whose service ended in 2022, may also have leaked. It recognized the abnormal access from an external monitoring notification on the night of 12.4 and reported to KISA, and a DB dump file containing personal data was found on the server. [Reported]

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu (데일리시큐) original article (12.13); search: 행복ICT 로컬푸드 해킹 원인 — no related follow-up reports; search: 행복ICT 로컬푸드 개인정보 유출 농가 해킹; search: 세종로컬푸드 개인정보 유출 정산계좌; search: 행복ICT 해킹·유출 로컬푸드 시스템 위탁 지자체 — no follow-up reports or cause announcement beyond Dailysecu

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing admin access to the outsourced member/producer management system.
- **Other regions' stores:** Review the other regions' local food systems run by Haengbok ICT as well. (based on inferred path)

## References

- Dailysecu, Haengbok ICT hacking damage expands; Sejong Local Food farm data leaked (2026.12.13): https://www.dailysecu.com/news/articleView.html?idxno=210203
- Dailysecu, [Exclusive] Haengbok ICT hack: signs that even personal data of Gimpo Local Food, which ended service in 2022, was leaked (2026.12.7): https://www.dailysecu.com/news/articleView.html?idxno=210044

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
