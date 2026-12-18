# [Incident Record] Kakao VX (카카오브이엑스) (VX Mall (브이엑스몰))

> Summary: Some customers' order, delivery and payment information; scope under investigation. Unauthorized external access to the shopping mall system, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1201-KAKAOVX-VXMALL |
| Target | Kakao VX (VX Mall) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 12.1 |
| Type | Unauthorized access (path undisclosed) |
| Damage | Some customers' order, delivery and payment information; scope under investigation |
| Cause | Unauthorized external access to the shopping mall system, path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 11.30: The company became aware of unauthorized access to the VX Mall system by an external unauthorized party and blocked the access path. [Official]
- 12.1: In a leak notification it said some customers' order information was queried, and reported to KISA and PIPC. It said passwords and full card numbers, expiry dates and CVCs were not leaked. [Official]
- 12.2: According to overseas reporting, the confirmed scope is 100 orders from August 2026, including names, contact details, addresses, order details, masked card numbers and approval numbers. [Reported]

## 2. Attack Techniques

- The company only said it was unauthorized access by an external unauthorized party and did not explain how the intrusion happened. The affected server was backed up and isolated, and IP-based access control was applied to a new server. [Official] ([VX Mall, [VX Mall] Notice of personal data leak (2026.12.1)](https://vx-mall.com/pages/board/post-detail.html?articleNo=1158637&boardNo=287468))
- It is investigating the scope of any further leak by analyzing shopping mall system call records. [Official] ([VX Mall, [VX Mall] Notice of personal data leak (2026.12.1)](https://vx-mall.com/pages/board/post-detail.html?articleNo=1158637&boardNo=287468))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: VX Mall leak notification; CyberDelegate article; domestic news search (no results)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Restrict shopping mall admin and order lookup functions to admin IPs (the IP access control the company applied) and add extra authentication to admin accounts.
- **Cause undisclosed:** Continuously analyze order lookup API call records to catch abnormal bulk queries early.

## References

- VX Mall, [VX Mall] Notice of personal data leak (2026.12.1): https://vx-mall.com/pages/board/post-detail.html?articleNo=1158637&boardNo=287468
- CyberDelegate, KakaoVX discloses VX-MALL data breach, warns of order-based phishing (2026.12.2): https://www.cyberdelegate.com/kakaovx-discloses-vx-mall-data-breach-warns-of-order-based-phishing/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
