# [Incident Record] SK Planet (SK플래닛) (Gifticon)

> Summary: Signs of leaked coupon serial numbers, refund accounts and more; scale not confirmed. Abnormal external access, path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1029-SKPLANET-GIFTICON |
| Target | SK Planet (Gifticon) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 10.29 |
| Type | Unauthorized access (path undisclosed) |
| Damage | Signs of leaked coupon serial numbers, refund accounts and more; scale not confirmed |
| Cause | Abnormal external access, path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.28: Around 6:40 p.m., abnormal external access to the Gifticon service was detected and blocked. When the actual leak began has not been confirmed. [Official]
- 10.29: Customers were told by text message of signs that names, phone numbers, emails, Gifticon serial numbers and refund accounts had leaked. The affected users and scale are under investigation. [Official]
- 10.29: The company said Gifticons confirmed as leaked would be voided and reissued, and actual losses fully compensated. [Reported]

## 2. Attack Techniques

- The company said only that it was abnormal access presumed to be an external hacking attack and did not disclose the access path. [Reported] ([Money Today Network (머니투데이방송, MTN), SK Planet leaks "Gifticon" serial numbers and other personal data in hack (2026.10.29)](https://news.mtn.co.kr/article/2026102920424752845))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: MTN; web search (SK Planet Gifticon leak)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check authentication and object-level authorization on the coupon lookup and refund APIs, and whether abnormal bulk queries are blocked.
- **Cause undisclosed:** Void and reissue suspected leaked coupons immediately, and monitor serial number use in real time.

## References

- MTN, SK Planet leaks "Gifticon" serial numbers and other personal data in hack (2026.10.29): https://news.mtn.co.kr/article/2026102920424752845

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
