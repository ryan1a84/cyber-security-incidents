# [Incident Record] SCCOMZ (에스씨컴즈) (operator of the T Membership paid survey)

> Summary: Partner contacts' emails, firms, roles, masked names and card numbers; scale undisclosed. System accessed after a breach of an external cloud service.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1231-SCCOMZ |
| Target | SCCOMZ (에스씨컴즈) (operator of the T Membership paid survey) |
| Category | Domestic |
| Occurred | 12.29 (confirmed) |
| Disclosed | 12.31 |
| Type | Supply chain |
| Damage | Partner contacts' emails, firms, roles, masked names and card numbers; scale undisclosed |
| Cause | System accessed after a breach of an external cloud service |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 12.29 or so: The company found that data had been viewed. [Reported]
- 12.31: A notice was posted. The IP was blocked and the service paused. T Membership card numbers were masked. [Reported]

## 2. Attack Techniques

- The cloud provider and the method are undisclosed. [Reported] ([Naeoe Economic TV, SCCOMZ cloud breach (2027.1.1)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030080))
- Where we looked: Naeoe Economic TV, a tracking site.

## 3. Prevention Checkpoints

- **External cloud:** Rotate integration keys and admin accounts and restrict source IPs.
- **Outsourced services:** Include staff contacts in vendor admin pages when checking for leaks.

## References

- Naeoe Economic TV, SCCOMZ cloud breach (2027.1.1): https://www.nbntv.co.kr/news/articleView.html?idxno=4030080

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
