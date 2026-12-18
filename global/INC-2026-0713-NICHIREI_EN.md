# [Incident Record] Nichirei Logistics Group (니치레이 로지스틱스 그룹) (Japan)

> Summary: Japan's largest cold-chain logistics company shut down systems, disrupting supply to KFC and supermarkets. Intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0713-NICHIREI |
| Target | Nichirei Logistics Group (Japan) |
| Category | Overseas |
| Occurred | - |
| Disclosed | 7.13 |
| Type | Ransomware |
| Damage | Cold-chain logistics paralyzed; ingredient supply disrupted at 1,300-plus KFC stores |
| Cause | Server intrusion; path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Nichirei Logistics, Japan's largest cold-chain logistics company, suffered a cyberattack and cut off its core systems [Official]. Some of its 140 cold-chain logistics centers nationwide stopped.
- 1,300-plus KFC Japan stores reduced menus and shortened hours due to ingredient supply disruption, and AEON, Hotto Motto and others also faced stockouts and delays [Reported].
- Because some servers held personal data, the company reported to the Personal Information Protection Commission. Check Point summarized that the company confirmed theft of data on about 5,000 customers and that RansomHouse claimed responsibility [Reported].

## 2. Attack Techniques

- The company reported a system failure on Monday (7.13) and later confirmed a server intrusion. It isolated core systems to stop the damage from spreading. [Official] ([The Record, Cyberattack on Japan's Nichirei logistics impacts KFC (2026.07)](https://therecord.media/cyberattack-japan-nichirei-logistics-impacts-kfc))
- It did not disclose the attacker or intrusion method, citing security reasons. [Reported] ([The Record, Cyberattack on Japan's Nichirei logistics impacts KFC (2026.07)](https://therecord.media/cyberattack-japan-nichirei-logistics-impacts-kfc))
- A ransomware attack halted delivery operations, and RansomHouse claimed responsibility and published some data. [Reported] ([Check Point Research, Threat Intelligence News 2026-07-27 (2026.07)](https://research.checkpoint.com/wp-content/uploads/2026/07/Threat_Intelligence_News_2026-07-27.pdf))
- The intrusion method and vulnerability type are undisclosed. Where we looked: The Record, Check Point weekly report. [Reported] ([The Record, Cyberattack on Japan's Nichirei logistics impacts KFC (2026.07)](https://therecord.media/cyberattack-japan-nichirei-logistics-impacts-kfc))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing externally exposed remote access devices and server admin accounts.
- **Logistics chain impact:** Prepare procedures in advance to handle major customers' shipments manually when logistics and warehouse systems stop.

## References

- The Record, Cyberattack on Nichirei Logistics disrupts KFC supply (2026.7.15): https://therecord.media/cyberattack-japan-nichirei-logistics-impacts-kfc
- Check Point Research, Threat Intelligence News (2026.7.27): https://research.checkpoint.com/wp-content/uploads/2026/07/Threat_Intelligence_News_2026-07-27.pdf

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
