# [Incident Record] Incheon International Airport Security (인천국제공항보안) (Douzone Bizon (더존비즈온) cloud ERP)

> Summary: Possible leak of current and former employees' resident registration numbers, salaries, health information, etc. Ransomware infection of an ERP server outsourced to Douzone Bizon's cloud center.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1212-IIAC-SECURITY |
| Target | Incheon International Airport Security (Douzone Bizon cloud ERP) |
| Category | Domestic |
| Occurred | 12.10 |
| Disclosed | 12.12 |
| Type | Ransomware |
| Damage | Possible leak of current and former employees' resident registration numbers, salaries, health information, etc. |
| Cause | Ransomware infection of an ERP server outsourced to Douzone Bizon's cloud center |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Reported] |
| Record Date | 2026-12-17 |

## 1. Incident Overview

- 12.10: Around 10 p.m., an ERP application server operated under outsourcing by Douzone Bizon's cloud center was infected with ransomware. [Reported]
- 12.12: The company isolated the infected server and blocked external communication, reported to KISA and others, and notified employees of a possible personal data leak. [Reported]
- 12.15: Reported that the affected data is current and former employees' names, resident registration numbers, contact info, addresses, HR records, salaries, severance pay, family relations, and health information, and that whether and how much actually leaked was not confirmed. [Reported]
- 12.15: No link was confirmed with the Douzone backup service breach disclosed by sister companies Incheon Airport Facilities Management (인천공항시설관리) (11.20) and KAC Airport Service (KAC공항서비스) (11.6). [Reported]
- 12.16: Announced that the ERP DB server holding personal data was not infected but was linked to the infected application server, so a leak is possible. Employee number, attendance, education, career, qualifications, and military service were added to the affected items, and accounts using the same password for ERP and groupware were changed. [Reported]

## 2. Attack Techniques

- An ERP application server operated under outsourcing at Douzone Bizon's cloud center was infected with ransomware. [Reported] ([Dailysecu (데일리시큐), Successive hacks at Incheon Airport subsidiaries… Douzone Bizon cloud security under scrutiny (2026.12.15)](https://www.dailysecu.com/news/articleView.html?idxno=210265))
- The ransomware family, initial access path, and any link to the October Douzone backup server breach were not disclosed. [Reported] ([Dailysecu, Successive hacks at Incheon Airport subsidiaries… Douzone Bizon cloud security under scrutiny (2026.12.15)](https://www.dailysecu.com/news/articleView.html?idxno=210265))

## 3. Prevention Checkpoints

- **Organizations with outsourced ERP:** Get confirmation from the cloud outsourced processor on server separation between clients and administrator access controls, and include an immediate-notification-on-breach clause in the outsourcing contract.
- **Security staff:** Integrate alerts so that bulk file changes and abnormal external communication on the outsourced ERP server can be received in real time together with the outsourced processor.
- **HR staff:** Encrypt resident registration numbers and health information kept in the ERP, and delete former employees' data once the retention period has passed.

## References

- Dailysecu, Successive hacks at Incheon Airport subsidiaries… Douzone Bizon cloud security under scrutiny (2026.12.15): https://www.dailysecu.com/news/articleView.html?idxno=210265
- Boannews (보안뉴스), Incheon International Airport Security suspects personal data leak from ERP application server ransomware (2026.12.16): https://www.boannews.com/news/articleView.html?idxno=148035

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 2
