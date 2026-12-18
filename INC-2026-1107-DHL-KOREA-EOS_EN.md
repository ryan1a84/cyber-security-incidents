# [Incident Record] DHL Korea (DHL코리아) (headquarters' employee satisfaction survey outsourced processor)

> Summary: Some personal data of domestic employees; items and headcount undisclosed. Unauthorized third-party access to the system of the survey (EOS) outsourced processor.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1107-DHL-KOREA-EOS |
| Target | DHL Korea (headquarters' employee satisfaction survey outsourced processor) |
| Category | Domestic |
| Occurred | 8.29 |
| Disclosed | 11.7 |
| Type | Outsourced processor breach |
| Damage | Some personal data of domestic employees; items and headcount undisclosed |
| Cause | Unauthorized third-party access to the system of the survey (EOS) outsourced processor |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 8.29: From 8.29 to 10.8, an unauthorized third party accessed the system of the outsourced processor for DHL headquarters' employee satisfaction survey (EOS) and downloaded some employee data. [Reported]
- 11.7: DHL Korea notified employees and reported to the PIPC. [Reported]
- 12.7: It became known through a Yonhap News report. [Reported]

## 2. Attack Techniques

- An unauthorized third party accessed the system of the external service provider to which DHL headquarters outsourced the EOS work and downloaded employee data. [Reported] ([Yonhap News (연합뉴스) (republished by Supple), DHL Korea employee personal data leaked repeatedly… at least 1,031 people (2026.12.7)](https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a))
- It was reported that after becoming aware, DHL headquarters deactivated the compromised account, revoked privileges and reset passwords (described as common measures for both cases). [Reported] ([Yonhap News (republished by Supple), DHL Korea employee personal data leaked repeatedly… at least 1,031 people (2026.12.7)](https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a))

## 3. Prevention Checkpoints

- **HR/procurement:** Reduce employee data passed to survey processors to the minimum fields and require multi-factor authentication on processor accounts.
- **Security monitoring:** Include a processor incident notification clause (notification deadline after awareness) in contracts — in this case, notification came a month after access ended.
- **Damage reduction:** Confirm destruction of data held by the processor after the survey ends.

## References

- Yonhap News (republished by Supple), DHL Korea employee personal data leaked repeatedly… at least 1,031 people (2026.12.7): https://supple.kr/news/cmxcc4wc7ifj6dgw0oh0fc27a

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
