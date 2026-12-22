# [Incident Record] NICE Information & Telecommunication (나이스정보통신) (VAN company)

> Summary: About 46,000 records, including shipment management account IDs and passwords. Intrusion into value-added service and shipment management systems; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1213-NICE-INFO |
| Target | NICE Information & Telecommunication (VAN company) |
| Category | Domestic |
| Occurred | 12.9 |
| Disclosed | 12.13 |
| Type | Web service intrusion |
| Damage | About 46,000 records, including shipment management account IDs and passwords. Separately, 13,516 local currency cards under investigation |
| Cause | Intrusion into value-added service and shipment management systems; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official] |
| Record Date | 2026-12-18 |

## 1. Incident Overview

- Intrusion into the merchant value-added service and terminal shipment management systems of a card payment relay (VAN) company; path undisclosed [Official].
- Intrusion at 23:28 on December 9, detected at 06:59 on December 10.
- Concerns: secondary intrusion into other business systems using the leaked head office and agency account IDs and passwords, and phishing targeting merchants demanding settlement account changes [Inferred].
- 12.12: At around 10 p.m., abnormal access was also confirmed in a separate system, the local currency management system. 13,516 cards from 7 local governments — Daejeon, Gongju, Gumi, Cheongdo, Gimje, Buan and Jeju — are under investigation for possible leakage. Of Ontong Daejeon's 12,259 records, 11,931 contained card numbers only, 286 included expiration dates, and 42 included CVCs as well. [Reported]
- 12.16: The company posted a notice of suspected leakage on its website, and on 12.15 advised 328 high-risk people to have their cards reissued. It did not say whether this was the same attack as the 12.9 intrusion. [Reported]
- 12.17: Gongju City announced a suspected card information leak affecting 622 Gongju Pay users. Forensics identified it as a compressed file on an internal server, and the city said there were no traces of external transfer or financial losses yet. It is providing text notifications, card reissuance and one year of compensation insurance. [Reported]

## 2. Attack Techniques

- The compromised shipment management system is based on SAP ERP. [Reported] ([Digital Today (디지털투데이) (English), NICE Information & Telecommunication leaks 45,980 records (2026.12)](https://digitaltoday.co.kr/en/view/138610/nice-information-telecommunication-data-breach-45980))
- Immediately upon confirmation at 06:59 on December 10, the company blocked the attacking IPs and locked accounts. [Official] ([Dailysecu (데일리시큐), NICE Information & Telecommunication leaks 45,980 records (2026.12.13)](https://www.dailysecu.com/news/articleView.html?idxno=210213))
- It conducted forensics and a web vulnerability investigation with an external specialist firm, but the results are undisclosed. [Reported] ([Digital Today (English), NICE Information & Telecommunication leaks 45,980 records (2026.12)](https://digitaltoday.co.kr/en/view/138610/nice-information-telecommunication-data-breach-45980))
- The company only stated that it applied emergency security patches. [Official] ([Dailysecu, NICE Information & Telecommunication leaks 45,980 records (2026.12.13)](https://www.dailysecu.com/news/articleView.html?idxno=210213))
- Whether the leaked account passwords were encrypted (hashed) was not disclosed. [Reported] ([Digital Today (English), NICE Information & Telecommunication leaks 45,980 records (2026.12)](https://digitaltoday.co.kr/en/view/138610/nice-information-telecommunication-data-breach-45980))
- In the local currency case, forensics found a compressed file of card information on an internal server. When and how the file was created was not disclosed. [Reported] ([Dailysecu, Suspected card information leak from NICE Information & Telecommunication's local currency management system (2026.12.16)](https://www.dailysecu.com/news/articleView.html?idxno=210272))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by checking the externally exposed screens and patches of the SAP ERP-based shipment management system.
- **Shipment management accounts:** Change all leaked head office and agency account passwords and prevent reuse.
- **Card data:** Delete expiration dates and CVCs remaining in the local currency management system, and replace card numbers with tokens.

## References

- Dailysecu, NICE Information & Telecommunication leaks 45,980 records (2026.12.13): https://www.dailysecu.com/news/articleView.html?idxno=210213
- Digital Today (English), NICE Information & Telecommunication leaks 45,980 records (2026.12): https://digitaltoday.co.kr/en/view/138610/nice-information-telecommunication-data-breach-45980
- Dailysecu, Suspected card information leak from NICE Information & Telecommunication's local currency management system, 13,516 records from 7 local governments under investigation (2026.12.16): https://www.dailysecu.com/news/articleView.html?idxno=210272
- Dailysecu, Card information of 622 Gongju Pay users suspected leaked in aftermath of NICE Information & Telecommunication hack (2026.12.17): https://www.dailysecu.com/news/articleView.html?idxno=210298

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2, 3.8, 4.5
