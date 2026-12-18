# [Incident Record] HYBE (하이브)

> Summary: Resident registration numbers, passports, card numbers, etc. of employees and vendor/partner staff; scale undisclosed. Abnormal access to an external vendor's document preview solution linked to electronic approval.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1018-HYBE |
| Target | HYBE |
| Category | Domestic |
| Occurred | 9.12–10.5 |
| Disclosed | 10.18 |
| Type | Supply chain (outsourced processor) |
| Damage | Resident registration numbers, passports, card numbers, etc. of employees and vendor/partner staff; scale undisclosed |
| Cause | Abnormal access to an external vendor's document preview solution linked to electronic approval |
| Impact Scale | Large |
| Attack Cost | Medium (inferred) |
| Initial Access Path (attacker view) | Via vendor/cloud (inferred) |
| Failed Control (practitioner view) | Vendor/cloud access (inferred) |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Abnormal access to an external vendor's document preview solution linked to electronic approval
- Two rounds of abnormal access on 9.12–13 and 10.3–5; the expense processing system was accessed the same way [Reported]
- Found during an internal security inspection; website notice on 10.18 [Reported]
- Attacking IPs and paths blocked; reported to KISA and the PIPC [Official]

## 2. Attack Techniques

- The first access occurred from 13:16 on September 12 to 11:14 on the 13th. [Reported] ([HuffPost Korea (허프포스트코리아), HYBE employee personal information leaked (2026.11)](https://www.huffingtonpost.kr/article/261751))
- The second access occurred from 22:41 on October 3 to 15:05 on the 5th. [Reported] ([HuffPost Korea, HYBE employee personal information leaked (2026.11)](https://www.huffingtonpost.kr/article/261751))
- The leaked documents were internal documents stored on the electronic approval server and the expense processing system. [Reported] ([HuffPost Korea, HYBE employee personal information leaked (2026.11)](https://www.huffingtonpost.kr/article/261751))
- Along with blocking the attacking IPs and paths, the document preview service was urgently suspended. [Reported] ([HuffPost Korea, HYBE employee personal information leaked (2026.11)](https://www.huffingtonpost.kr/article/261751))

## 3. Prevention Checkpoints

- **Document preview:** Block external access paths to the preview solution linked to electronic approval.
- **Preview logs:** Log document requests to the preview solution and alert on bulk lookups.
- **Approval attachments:** Mask resident registration numbers, passport numbers and card numbers in electronic approval and expense attachments before storing them.

## References

- SBS Biz, 420,000 personal information records leaked from HYBE fan platform Weverse (2026.9.7): https://biz.sbs.co.kr/amp/article/20000333058
- Dealsite (딜사이트), HYBE's Weverse leaks 420,000 personal information records… confirmed belatedly via external tip (2026.9.13): https://dealsite.co.kr/articles/168756
- SBS Biz, HYBE leaks employees' passport and card numbers and other personal information… "We deeply apologize" (2026.11.2): https://biz.sbs.co.kr/amp/article/20000343695
- Money Today Broadcasting (MTN), Resident registration numbers of employees and vendors stolen... HYBE personal information leak incident (2026.11.3): https://news.mtn.co.kr/article/2026110309330019676
- HuffPost Korea, HYBE employee personal information leaked (2026.11): https://www.huffingtonpost.kr/article/261751

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
