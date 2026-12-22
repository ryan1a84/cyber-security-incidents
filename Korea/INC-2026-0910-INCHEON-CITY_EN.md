# [Incident Record] Incheon Metropolitan City (인천광역시) (Company A, vendor of goods-management service contractor)

> Summary: Resident registration numbers of about 700 employees (1,074 records notified by NIS). Employee information held without authorization by a vendor with no contract was exfiltrated by hacking.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0910-INCHEON-CITY |
| Target | Incheon Metropolitan City (인천광역시) (Company A, vendor of goods-management service contractor) |
| Category | Domestic |
| Occurred | Undisclosed |
| Disclosed | 9.10 |
| Type | Vendor hacking |
| Damage | Resident registration numbers of about 700 employees (1,074 records notified by NIS) |
| Cause | Employee information held without authorization by a vendor with no contract was exfiltrated by hacking |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Assets/data |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 9.7: The National Intelligence Service (NIS, 국정원), which confirmed signs of the leak through a hacker's tip, notified Incheon City and asked it to verify 1,074 records. [Reported]
- 9.10: The city disclosed that Company A, a software developer and vendor of its goods-management service contractor, had held without authorization employee resident registration numbers created before 2013, and said that on cross-checking, about 700 records were confirmed as actual employee information. [Reported]
- 9.10: The city deleted the data, reviewed unauthorized access history, took emergency protective measures and requested a police investigation of Company A. The time of the hack and the scope of exfiltration are under investigation. [Reported]

## 2. Attack Techniques

- The NIS confirmed, through a tip from a hacker, that Company A held the personal data and that there were signs of a leak. [Reported] ([Newspim (뉴스핌), Personal data of 700 Incheon City officials leaked… private company holding the data caught (2026.9.10)](https://www.newspim.com/news/view/20260910001173))
- Company A was a vendor of the goods-management service contractor and had no direct contract with the city; the city said it never provided resident registration numbers. [Reported] ([New Daily (뉴데일리), About 700 records of Incheon City officials' personal data leaked... private company caught (2026.9.11)](https://ic.newdaily.co.kr/site/data/html/2026/09/11/2026091100004.html))
- The data held by Company A was reported to have been exfiltrated by hacking. [Reported] ([Kyeongin Ilbo (경인일보), Personal data of 1,074 Incheon City employees leaked to outside company… investigation requested (2026.9.10)](https://www.kyeongin.com/article/1770623))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Kyeongin Ilbo; Newspim; New Daily

## 3. Prevention Checkpoints

- **Cause undisclosed:** At the end of a service contract, confirm destruction of personal data held by development and subcontracting companies, and do not use real resident registration numbers during development.
- **Cause undisclosed:** Bring outsourcing relationships, including sub-subcontractors, under management and regularly check the data they hold.

## References

- Kyeongin Ilbo, Personal data of 1,074 Incheon City employees leaked to outside company… investigation requested (2026.9.10): https://www.kyeongin.com/article/1770623
- Newspim, Personal data of 700 Incheon City officials leaked… private company holding the data caught (2026.9.10): https://www.newspim.com/news/view/20260910001173
- New Daily, About 700 records of Incheon City officials' personal data leaked... private company caught (2026.9.11): https://ic.newdaily.co.kr/site/data/html/2026/09/11/2026091100004.html

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
