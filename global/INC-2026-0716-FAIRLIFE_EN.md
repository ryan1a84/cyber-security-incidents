# [Incident Record] Fairlife (Coca-Cola Subsidiary, USA)

> Summary: US production halted at Coca-Cola subsidiary Fairlife. Ransomware; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0716-FAIRLIFE |
| Target | Fairlife (Coca-Cola Subsidiary, USA) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.16 |
| Type | Ransomware |
| Damage | Dairy production at US plants temporarily halted |
| Cause | Ransomware intrusion; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Coca-Cola reported a ransomware attack on its subsidiary Fairlife in an SEC 8-K [Official]. Even production-related systems were accessed, and production at US plants stopped.
- Canadian production was unaffected, and it said there were no issues with product quality or safety.
- Comparitech summarized that most production resumed about 10 days later and that the Anubis group claimed theft of about 1TB [Reported].

## 2. Attack Techniques

- It said it activated incident response and business continuity procedures after detecting unauthorized access. [Official] ([BleepingComputer, Coca-Cola says Fairlife ransomware attack halts US dairy production (2026.07)](https://bleepingcomputer.com/news/security/coca-cola-says-fairlife-ransomware-attack-halts-us-dairy-production))
- Production-related systems were accessed, and production at US plants was temporarily halted. [Official] ([BleepingComputer, Coca-Cola says Fairlife ransomware attack halts US dairy production (2026.07)](https://bleepingcomputer.com/news/security/coca-cola-says-fairlife-ransomware-attack-halts-us-dairy-production))
- The Anubis group claimed responsibility and theft of about 1TB of data. [Claimed] ([Comparitech, Ransomware roundup: July 2026 (2026.08)](https://www.comparitech.com/news/ransomware-roundup-july-2026/))
- The intrusion method and vulnerability type are undisclosed. Where we looked: BleepingComputer (citing the 8-K), Comparitech, WiseGuru weekly roundup. [Reported] ([WiseGuru, Weekly Review 2026-07-20 (2026.07)](https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing the patch status of externally exposed equipment (VPN, Citrix, etc.) and MFA on remote access accounts.
- **IT/OT separation:** Segment networks and monitor boundaries so that even if the business network is breached, it does not spread to the production equipment control network.

## References

- BleepingComputer, Coca-Cola's Fairlife halts US production due to ransomware (2026.7.16): https://bleepingcomputer.com/news/security/coca-cola-says-fairlife-ransomware-attack-halts-us-dairy-production
- Comparitech, Ransomware roundup: July 2026 (2026.8.5): https://www.comparitech.com/news/ransomware-roundup-july-2026/
- WiseGuru, Weekly Review 2026-07-20 (2026.7.20): https://buttondown.com/WiseGuru/archive/weekly-review-2026-07-20/

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
