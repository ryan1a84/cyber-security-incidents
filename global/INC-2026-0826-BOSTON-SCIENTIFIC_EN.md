# [Incident Record] Boston Scientific (medical devices, US)

> Summary: Worldwide order processing and shipping halted; earnings outlook lowered. IT system breach; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0826-BOSTON-SCIENTIFIC |
| Target | Boston Scientific (medical devices, US) |
| Category | Overseas |
| Occurred | 8.25 |
| Disclosed | 8.26 |
| Type | Service outage |
| Damage | Worldwide order processing and shipping halted; earnings outlook lowered |
| Cause | IT system breach; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Medical device maker Boston Scientific disclosed in an SEC 8-K that a cyber incident on August 25 halted worldwide order processing and shipping [Official]. In an additional filing on September 8, it said it would miss its Q3 and full-year earnings outlook.

## 2. Attack Techniques

- After detection on August 25, it activated response procedures and called in outside experts; access to some systems and business apps was blocked, halting order processing and shipping. [Official] ([StockTitan (SEC 8-K summary), Boston Scientific hit by cyber incident disrupting orders (2026.08)](https://www.stocktitan.net/sec-filings/BSX/8-k-boston-scientific-corp-reports-material-event-b8ae29e2989d.html))
- Production was also affected, to the point that employees at the Cork, Ireland plant were sent home, and the September 8 8-K said the impact on results was material. [Reported] ([HIPAA Journal, Boston Scientific Unlikely to Meet 2026 Sales and Profit Forecast Due to Cyberattack (2026.09)](https://www.hipaajournal.com/boston-scientific-cyberattack/))
- It did not disclose whether it was ransomware, whether data was exfiltrated or the intrusion path, and no group claimed the attack. [Reported] ([HIPAA Journal, Boston Scientific Unlikely to Meet 2026 Sales and Profit Forecast Due to Cyberattack (2026.09)](https://www.hipaajournal.com/boston-scientific-cyberattack/))
- Where we looked: SEC 8-K (StockTitan summary), HIPAA Journal.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First review externally facing devices and admin accounts, and trust relationships between central IT and plant/logistics systems.
- **Availability:** Define in advance manual and alternate procedures and a recovery order that let order and shipping systems run even when cut off from central IT.

## References

- StockTitan (SEC 8-K summary), Boston Scientific hit by cyber incident disrupting orders (2026.08.26): https://www.stocktitan.net/sec-filings/BSX/8-k-boston-scientific-corp-reports-material-event-b8ae29e2989d.html
- HIPAA Journal, Boston Scientific Unlikely to Meet 2026 Sales and Profit Forecast Due to Cyberattack (2026.09): https://www.hipaajournal.com/boston-scientific-cyberattack/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
