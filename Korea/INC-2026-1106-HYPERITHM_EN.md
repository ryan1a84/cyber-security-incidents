# [Incident Record] Hyperithm (하이퍼리즘) (business server and cloud storage)

> Summary: Names and contact details in business documents, some resident registration numbers and bank accounts. Unauthorized access to a business server followed by exfiltration of documents from cloud storage.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1106-HYPERITHM |
| Target | Hyperithm (business server and cloud storage) |
| Category | Domestic |
| Occurred | 10.30 |
| Disclosed | 11.6 |
| Type | Unauthorized server access |
| Damage | Names and contact details in business documents, some resident registration numbers and bank accounts |
| Cause | Unauthorized access to a business server followed by exfiltration of documents from cloud storage |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.30: An external attacker accessed a business server without authorization and reached cloud storage holding general administrative documents. [Official]
- 11.3: The company detected the incident, stopped operating the server, and blocked the access path and related accounts. [Official]
- 11.6: It posted a 'Notice and apology regarding personal data leak' on its website. Dailysecu (데일리시큐) reported that names, affiliations, positions, contact details, messenger IDs, addresses, resident registration numbers and bank account information were included, varying by person. [Official/Reported]
- 11.7: Newsway (뉴스웨이) reported the leaked items as names, affiliations, positions, emails and phone numbers, and that no direct financial damage was confirmed. The number of affected people was not disclosed. [Reported]

## 2. Attack Techniques

- After accessing the business server, the attacker used it to reach external cloud storage holding general administrative documents. [Official] ([Dailysecu, Digital asset manager 'Hyperithm' hacked… even resident registration numbers and bank account information leaked (2026.11.8)](https://www.dailysecu.com/news/articleView.html?idxno=209388))
- It took four days from intrusion to detection; the server intrusion method and how cloud access privileges were obtained were not disclosed. [Reported] ([Dailysecu, Digital asset manager 'Hyperithm' hacked… even resident registration numbers and bank account information leaked (2026.11.8)](https://www.dailysecu.com/news/articleView.html?idxno=209388))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; Newsway; web search (Hyperithm notice)

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check and revoke cloud storage credentials and tokens stored on business servers, and bind server-to-storage access with least privilege and conditional access.
- **Cause undisclosed:** Separate administrative documents containing resident registration numbers and bank accounts from general business storage, and turn on bulk download alerts to shorten the four-day detection time.

## References

- Dailysecu, Digital asset manager 'Hyperithm' hacked… even resident registration numbers and bank account information leaked (2026.11.8): https://www.dailysecu.com/news/articleView.html?idxno=209388
- Newsway, Hyperithm personal data leak··· unauthorized access to business server (2026.11.7): https://newsway.co.kr/news/view?ud=2026110711263156439

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
