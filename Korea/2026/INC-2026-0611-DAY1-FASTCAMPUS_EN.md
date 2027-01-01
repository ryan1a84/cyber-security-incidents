# [Incident Record] Day1 Company (데이원컴퍼니) (Fastcampus (패스트캠퍼스))

> Summary: Estimated hundreds of thousands to 1 million people; resident registration numbers and card numbers of some instructors. Intrusion into the internal IT management system via a stolen GitHub master account key.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0611-DAY1-FASTCAMPUS |
| Target | Day1 Company (Fastcampus) |
| Category | Domestic |
| Occurred | 5.9 |
| Disclosed | 6.11 |
| Type | GitHub account key theft |
| Damage | Estimated hundreds of thousands\~1 million people; resident registration numbers and card numbers of some instructors |
| Cause | Intrusion into the internal IT management system via a stolen GitHub master account key |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Use of accounts/keys |
| Failed Control (practitioner view) | Accounts/keys/sessions |
| ATT&CK Initial Access | T1078 Valid Accounts (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Intrusion into the internal IT management system via a stolen GitHub master account key
- 5.9 first intrusion by an outsider, 6.8 incident detected [Official]
- Customers and instructors of eight platforms including Fastcampus, Coloso and Zero-base affected [Reported]
- Account keys and key privileges deleted; 6.11 report to the Personal Information Protection Commission (PIPC) and customer notification [Official]

## 2. Attack Techniques

- The company said the GitHub master account key was stolen 'at an unknown time'. [Official] ([News1 (뉴스1), The 'GitHub key' that became a hacker target (2026.6.12)](https://v.daum.net/v/20260612053155323))
- How the key leaked and the exact intrusion path have not been confirmed beyond the company's explanation. [Reported] ([News1, The 'GitHub key' that became a hacker target (2026.6.12)](https://v.daum.net/v/20260612053155323))
- Addresses, job information and delivery notes of some partner services may also have been exposed. [Official] ([Digital Daily (디지털데일리), Day1 Company personal data leak (2026.6.11)](https://www.ddaily.co.kr/page/view/2026061115551484107))

## 3. Prevention Checkpoints

- **GitHub master key:** Split privileges so that a single key cannot reach the internal IT management system.
- **Key usage history:** Get immediate alerts on GitHub key use from unfamiliar IPs or at unusual times.
- **Instructor resident registration numbers:** Separate instructors' resident registration numbers and card numbers from the management system and encrypt them.

## References

- Digital Daily, Adult education platform 'Day1 Company' personal data leak… instructors also affected (2026.6.11): https://www.ddaily.co.kr/page/view/2026061115551484107
- News1, Day1 Company customer data leak… GitHub master key stolen (2026.6.11): https://www.news1.kr/amp/it-science/internet-platform/6194981
- News1, The 'GitHub key' that became a hacker target (2026.6.12): https://v.daum.net/v/20260612053155323

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8 and 4.5
