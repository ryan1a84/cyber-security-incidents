# [Incident Record] LEGOLAND Korea Resort (레고랜드 코리아 리조트)

> Summary: Customer names, addresses and admission ticket barcodes; scale undisclosed. Additional unauthorized access to the ticketing system of the reservation system operator (accesso).

| Field | Value |
|---|---|
| Incident ID | INC-2026-1207-LEGOLAND-KOREA |
| Target | LEGOLAND Korea Resort |
| Category | Domestic |
| Occurred | 11.22 |
| Disclosed | 12.7 |
| Type | Supply chain (outsourced processor) |
| Damage | Customer names, addresses and admission ticket barcodes; scale undisclosed |
| Cause | Additional unauthorized access to the ticketing system of the reservation system operator (accesso) |
| Impact Scale | Small |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-15 |

## 1. Incident Overview

- Additional unauthorized access to the ticketing system of the reservation system operator (accesso)
- 11.14 first accesso hack; annual pass information viewed [Reported]
- 11.22 additional unauthorized access; recognized on 12.3 via notice from the operator [Reported]
- 12.6 individual emails; 12.7 additional notice on website [Official]

### Downstream/chain impact and follow-up notices

- 11.17: Due to the same breach of operator accesso's ticketing system, SEA LIFE Busan Aquarium (씨라이프 부산 아쿠아리움) also announced that some annual pass customers' names, encrypted dates of birth, addresses, emails, phone numbers and barcode numbers had been viewed. [Reported]

## 2. Attack Techniques

- LEGOLAND Japan said a third party gained access by exploiting a vulnerability in the accesso ticketing platform. [Official] ([Australasian Leisure Management, accesso reports cyber security incident (2026.12.4)](https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators))
- accesso reportedly fixed the vulnerability, added security measures, and had an external specialist firm investigate. [Reported] ([Australasian Leisure Management, accesso reports cyber security incident (2026.12.4)](https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators))
- LEGOLAND Japan was notified on November 15, and LEGOLAND Korea and SEA LIFE Busan on November 16. [Reported] ([Australasian Leisure Management, accesso reports cyber security incident (2026.12.4)](https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators))
- On the same platform, information and barcode numbers of about 150,000 LEGOLAND Japan annual pass customers were exposed. [Reported] ([ScanNetSecurity, Personal information leak of LEGOLAND Japan annual passport purchasers (2026.11.30)](https://scan.netsecurity.ne.jp/article/2026/11/30/56927.html))
- accesso also disclosed unauthorized access to part of its internal systems on August 3, but any link to this case is undisclosed. [Reported] ([Australasian Leisure Management, accesso reports cyber security incident (2026.12.4)](https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators))

## 3. Prevention Checkpoints

- **Reservation outsourced processor:** Get confirmation from the outsourced processor of the results of fixing the ticketing platform vulnerability.
- **Outsourced processor notification:** After the first breach notice, jointly track whether there is any further access.
- **Admission ticket barcodes:** Reissue leaked annual pass barcodes to invalidate them.

## References

- Dailysecu (데일리시큐), LEGOLAND Korea confirms additional hacking damage… admission ticket barcodes exposed (2026.12.7): https://www.dailysecu.com/news/articleView.html?idxno=210047
- Dailysecu, LEGOLAND Korea customer information leaked… reservation system operator hacked (2026.11.17): https://www.dailysecu.com/news/articleView.html?idxno=209568
- Australasian Leisure Management, accesso reports cyber security incident (2026.12.4): https://www.ausleisure.com.au/news/accesso-reports-cyber-security-incident-with-potential-implications-for-attractions-operators
- ScanNetSecurity, Personal information leak of LEGOLAND Japan annual passport purchasers (2026.11.30): https://scan.netsecurity.ne.jp/article/2026/11/30/56927.html
- Dailysecu, SEA LIFE Busan Aquarium customer information leaked… reservation system operator hacked (2026.11.17): https://www.dailysecu.com/news/articleView.html?idxno=209575
- Digital Daily (디지털데일리), LEGOLAND annual member information stolen… "checking time of occurrence and scale of damage" (2026.11.17): https://www.ddaily.co.kr/page/view/2026111710470743944

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapters 2, 3.8, 4.5
