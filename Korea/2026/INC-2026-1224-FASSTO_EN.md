# [Incident Record] FASSTO Robotics (파스토로보틱스) (logistics system and website inquiries)

> Summary: Delivery customers' names, phones, addresses, orders; 1:1 inquiries; scale undisclosed. Automated access to the logistics system; inquiries viewed without permission.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-FASSTO |
| Target | FASSTO Robotics (파스토로보틱스) (logistics system and website inquiries) |
| Category | Domestic |
| Occurred | 11.8 |
| Disclosed | 12.24 |
| Type | Web service intrusion |
| Damage | Delivery customers' names, phones, addresses, orders; 1:1 inquiries; scale undisclosed |
| Cause | Automated access to the logistics system; inquiries viewed without permission |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Direct web/API attack (inferred) |
| Failed Control (practitioner view) | Authentication/authorization (inferred) |
| ATT&CK Initial Access | T1190 Exploit Public-Facing Application (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2027-01-02 |

## 1. Incident Overview

- 11.8: The logistics system saw fast, automated abnormal access. The company suspects AI was used. [Reported]
- 12.17 about 00:30: Website 1:1 inquiries were viewed. A notice went up on 12.24 and was corrected on 12.31. [Reported]
- 12.31: Log analysis also confirmed the logistics leak, and it was announced. Sources differ on the confirmation date, 11.29 or 12.29. [Reported]
- Customers of wallet maker IoTrust (D'CENT), a delivery client, are included. This is separate from the September coin theft (INC-2026-0916-DCENT). [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. The route to the inquiry page was blocked. [Reported] ([Naeoe Economic TV, FASSTO Robotics breached twice (2027.1.1)](https://www.nbntv.co.kr/news/articleView.html?idxno=4030074))
- Where we looked: Naeoe Economic TV, a tracking site. The notices were not read directly.

## 3. Prevention Checkpoints

- **Delivery lookups:** Block sequential number lookups and separate rights by client. (based on inferred path)
- **Wallet buyers:** Addresses of hardware wallet buyers fuel targeted phishing. Delete them after delivery.

## References

- Naeoe Economic TV, FASSTO Robotics breached twice (2027.1.1): https://www.nbntv.co.kr/news/articleView.html?idxno=4030074

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
