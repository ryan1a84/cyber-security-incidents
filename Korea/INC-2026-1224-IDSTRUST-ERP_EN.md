# [Incident Record] IDS&TRUST (아이디에스앤트러스트) (Daewoong Pharmaceutical affiliate, ERP system)

> Summary: Names, emails and contacts of staff and partners may have leaked; scale undisclosed. Outside breach and server infection of the ERP system; path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-1224-IDSTRUST-ERP |
| Target | IDS&TRUST (아이디에스앤트러스트) (Daewoong Pharmaceutical affiliate, ERP system) |
| Category | Domestic |
| Occurred | 12.11 (noticed) |
| Disclosed | 12.24 |
| Type | Server infection |
| Damage | Names, emails and contacts of staff and partners may have leaked; scale undisclosed |
| Cause | Outside breach and server infection of the ERP system; path undisclosed |
| Impact Scale | Small |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Undisclosed (path undisclosed) |
| Evidence | [Reported] |
| Record Date | 2026-12-25 |

## 1. Incident Overview

- 12.11: Signs of a breach were found in the ERP system. [Reported]
- The infected server was isolated and rebuilt. KISA was told. [Reported]
- 12.24: The website notice was reported. Actual exfiltration and customer impact are not confirmed. [Reported]

## 2. Attack Techniques

- The intrusion method and flaw type are undisclosed. [Reported] ([Dailysecu, ERP breach at Daewoong affiliate IDS&TRUST (2026.12.24)](https://www.dailysecu.com/news/articleView.html?idxno=210474))
- Whether it was ransomware was not stated. [Reported] ([Dailysecu, ERP breach at Daewoong affiliate IDS&TRUST (2026.12.24)](https://www.dailysecu.com/news/articleView.html?idxno=210474))
- Where we looked: Dailysecu report.

## 3. Prevention Checkpoints

- **Cause undisclosed:** First check outside routes and maintenance accounts of the ERP server.
- **Customers:** Firms using its ERP services should check linked accounts and access logs.

## References

- Dailysecu, ERP breach at Daewoong affiliate IDS&TRUST (2026.12.24): https://www.dailysecu.com/news/articleView.html?idxno=210474

---
Source: 2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec), Chapter 2
