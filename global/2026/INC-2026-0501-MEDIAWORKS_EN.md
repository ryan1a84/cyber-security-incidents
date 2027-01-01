# [Incident Record] Mediaworks (Hungarian pro-government media company, Hungary)

> Summary: World Leaks published 8.5TB of internal files; the company confirmed the breach. Intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0501-MEDIAWORKS |
| Target | Mediaworks (Hungarian pro-government media company, Hungary) |
| Category | Overseas |
| Occurred | Undisclosed |
| Disclosed | 5.1 |
| Type | Ransomware |
| Damage | 8.5TB of internal files published (payroll, contract and financial documents) |
| Cause | Data theft and extortion by World Leaks; path undisclosed |
| Impact Scale | Medium |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Hungarian pro-government media company Mediaworks confirmed the breach on May 1 after World Leaks published the data, and began an investigation [Official]. World Leaks is a group that only steals data and extorts, without encryption [Reported].

## 2. Attack Techniques

- Mediaworks said a significant amount of illegally obtained data may have fallen into the hands of unauthorized people. [Official] ([The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05)](https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm))
- World Leaks posted about 8.5TB on its leak site, and local media said it contained payroll records, contracts, financial statements and internal communications. [Reported] ([The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05)](https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm))
- World Leaks is the group Hunters International rebranded as in early 2025, focusing on data theft and extortion rather than file encryption. [Reported] ([The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05)](https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm))
- The company asked journalists not to report on the leaked material. [Official] ([The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05)](https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm))
- The intrusion method and vulnerability type are undisclosed.
- Where we looked: The Record, Check Point Research weekly threat intelligence (5.11), CM Alliance May roundup.

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing remote access devices and mail/collaboration accounts.
- **Bulk exfiltration:** Get alerts on TB-scale outbound transfers from file servers and cloud storage.

## References

- The Record, Ransomware group claims breach of pro-Orbán media firm (2026.05.04): https://therecord.media/ransomware-group-claims-breach-of-pro-orban-media-firm
- Check Point Research, Threat Intelligence News (May 11, 2026) (2026.05.11): https://research.checkpoint.com/wp-content/uploads/2026/05/Threat_Intelligence_News_2026-05-11.pdf
- CM Alliance, Biggest Cyber Attacks, Data Breaches & Ransomware Attacks of May 2026 (2026.06): https://cm-alliance.com/cybersecurity-blog/biggest-cyber-attacks-data-breaches-ransomware-attacks-of-may-2026

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
