# [Incident Record] Sono Station (소노스테이션) (funeral-service membership, I'm Ready Mall)

> Summary: After vendor staff, general members' ID, hashed password, contacts, address and CI leaked. Unauthorized access to information systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1209-SONO-STATION |
| Target | Sono Station (소노스테이션) (funeral-service membership, I'm Ready Mall) |
| Category | Domestic |
| Occurred | 11.14 (inferred) |
| Disclosed | 12.09 |
| Type | Unauthorized outside access |
| Damage | Members' ID, hashed password, name, contacts, address, CI and 10 fields; vendor data; scale undisclosed |
| Cause | Unauthorized outside access to information systems; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-23 |

## 1. Incident Overview

- 11.14: Abnormal outside access is believed to have started. On 12.3 the company confirmed unauthorized access to its information systems. [Reported]
- 12.9 and 12.11: It announced the (possible) leak of vendor business and contact data and vendor work account data. [Reported]
- 12.22: It added that general members' ID, one-way hashed password, member number, name, date of birth, gender, email, mobile, address and CI (possibly) leaked. The number affected was not disclosed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Dailysecu, 소노스테이션 해킹 피해 확대…협력사 임직원 이어 일반 회원 개인정보도 유출 (2026.12.22)](https://www.dailysecu.com/news/articleView.html?idxno=210430))
- Stopping the I'm Ready Mall admin service and changing API keys suggest an admin function or API may have been used. [Inferred] ([Dailysecu, same article](https://www.dailysecu.com/news/articleView.html?idxno=210430))
- Where we looked: Dailysecu report, searches on the company notice.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Open mall admin functions only from the internal network or allowed IPs, and rotate API keys regularly.
- **Detection:** About 3 weeks passed from the start of access (11.14) to confirmation (12.3). Alert on bulk admin or API queries.

## References

- Dailysecu, 소노스테이션 해킹 피해 확대…협력사 임직원 이어 일반 회원 개인정보도 유출 (2026.12.22): https://www.dailysecu.com/news/articleView.html?idxno=210430

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
