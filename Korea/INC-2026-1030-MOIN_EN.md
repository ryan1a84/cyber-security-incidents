# [Incident Record] MOIN (모인) (corporate overseas remittance MOIN Biz Plus)

> Summary: About 1,400 people; ID card copies, resident registration numbers, accounts, etc. Supporting document files accessed through external hacking; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1030-MOIN |
| Target | MOIN (corporate overseas remittance MOIN Biz Plus) |
| Category | Domestic |
| Occurred | 10.23 |
| Disclosed | 10.30 |
| Type | Unauthorized access (path undisclosed) |
| Damage | About 1,400 people; ID card copies, resident registration numbers, accounts, etc. |
| Cause | Supporting document files accessed through external hacking; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Official/Reported] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- 10.23: At around 2:30 a.m., supporting document files submitted to the corporate overseas remittance service were leaked through external hacking. [Official]
- 10.29: The company confirmed the leak during its own monitoring and investigation, blocked the intrusion path, and replaced access rights and credentials. [Official]
- 10.30: It posted a notice on its website. Documents submitted before October 19, 2023 are affected, including ID card copies, resident registration numbers, passport numbers, account numbers and family relation certificates. [Official]
- 11.1: It was reported that about 1,400 people were affected and that the company reported to the Personal Information Protection Commission (PIPC), KISA and the Financial Supervisory Service (FSS). It stated that the remittance service for individual customers, funds and transaction histories were not affected. [Reported]

## 2. Attack Techniques

- Through external hacking, supporting document files submitted to the corporate service 'MOIN Biz Plus' were accessed. The specific intrusion path was not disclosed. [Reported] ([Dailysecu (데일리시큐), MOIN corporate overseas remittance service hacked… personal data in supporting documents of about 1,400 people leaked (2026.11.1)](https://www.dailysecu.com/news/articleView.html?idxno=209225))
- It was reported that the company became aware of the leak and reported it six days after it occurred. [Reported] ([YTN, Data leak at an overseas remittance service company too... authorities step up inspections (2026.11.1)](https://ytn.co.kr/_ln/0102_202611011611566303))
- Beyond the above, the intrusion method and vulnerability type are undisclosed.
  - Where we looked: Dailysecu; YTN

## 3. Prevention Checkpoints

- **Cause undisclosed:** Check the access keys, permissions and external exposure of the supporting document storage (file server, object storage), and destroy documents past their retention period.
- **Cause undisclosed:** Detect bulk downloads of document files in real time to shorten the six days it took to notice.

## References

- Dailysecu, MOIN corporate overseas remittance service hacked… personal data in supporting documents of about 1,400 people leaked (2026.11.1): https://www.dailysecu.com/news/articleView.html?idxno=209225
- YTN, Data leak at an overseas remittance service company too... authorities step up inspections (2026.11.1): https://ytn.co.kr/_ln/0102_202611011611566303

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
