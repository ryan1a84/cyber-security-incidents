# [Incident Record] Daiichikosho (Outsourced Processor Nippon Columbia, Japan)

> Summary: Malware on a PC of outsourced processor Nippon Columbia raises concern over exposure of 8.63 million karaoke customer records. Infection path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1008-DAIICHI-KOSHO-NCG |
| Target | Daiichikosho (Outsourced Processor Nippon Columbia, Japan) |
| Category | Overseas |
| Occurred | 10.5 |
| Disclosed | 10.8 |
| Type | Data leak |
| Damage | Possible exposure of 8.63 million karaoke customer records and 90,000 employee records |
| Cause | Malware infection on a PC of the personal information outsourced processor's employee |
| Impact Scale | Medium |
| Attack Cost | Medium |
| Initial Access Path (attacker view) | Via vendor/cloud |
| Failed Control (practitioner view) | Vendor/cloud access |
| ATT&CK Initial Access | T1199 Trusted Relationship (inferred mapping) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Daiichikosho, Japan's largest karaoke company, disclosed a malware infection on an employee PC at Nippon Columbia Group (NCG), its personal information outsourced processor [Official].
- Names, dates of birth, phone numbers and emails of about 8.63 million customers of karaoke chains such as Big Echo and about 90,000 employees may have been exposed [Official].
- NCG notified the company on October 5 and isolated the PC the next day. Actual leakage and fraudulent point use have not been confirmed [Official].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- NCG reset passwords and other credentials, and said Daiichikosho's own systems were not breached. [Official] ([BleepingComputer, Nippon Columbia malware incident exposes 8.6 million karaoke fan records (2026.10.11)](https://www.bleepingcomputer.com/news/security/nippon-columbia-malware-incident-exposes-86-million-karaoke-fan-records/))
- The malware infection path and type were not disclosed. [Reported] ([BleepingComputer, Nippon Columbia malware incident exposes 8.6 million karaoke fan records (2026.10.11)](https://www.bleepingcomputer.com/news/security/nippon-columbia-malware-incident-exposes-86-million-karaoke-fan-records/))
- Where we looked: Impress Watch and BleepingComputer reports summarizing the Daiichikosho notice.

## 3. Prevention Checkpoints

- **Outsourced processor endpoints:** Make EDR and data exfiltration controls on outsourced processor PCs that handle customer data a contractual requirement.
- **Scope of outsourced data:** Limit the customer data an outsourced processor can access to the fields and period needed for the work.

## References

- Impress Watch, Information leaks don't stop: Lawson, Skyticket, Daiichikosho and others (2026.10.9): https://www.watch.impress.co.jp/docs/news/2147072.html
- BleepingComputer, Nippon Columbia malware incident exposes 8.6 million karaoke fan records (2026.10.11): https://www.bleepingcomputer.com/news/security/nippon-columbia-malware-incident-exposes-86-million-karaoke-fan-records/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
