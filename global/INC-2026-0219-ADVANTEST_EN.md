# [Incident Record] Advantest (Japan)

> Summary: SSNs, passports, driver's licenses and medical information leaked; total undisclosed. Ransomware; intrusion path undisclosed.

| Field | Value |
|---|---|
| Incident ID | INC-2026-0219-ADVANTEST |
| Target | Advantest (Japan) |
| Category | Overseas |
| Occurred | 2.15 |
| Disclosed | 2.19 |
| Type | Ransomware |
| Damage | SSNs, passports, driver's licenses and medical information leaked; total undisclosed |
| Cause | Ransomware; intrusion path undisclosed |
| Impact Scale | Large |
| Attack Cost | Unknown |
| Initial Access Path (attacker view) | Undisclosed |
| Failed Control (practitioner view) | Undisclosed |
| ATT&CK Initial Access | Unknown (path undisclosed) |
| Evidence | [Overseas (Official/Reported)] |
| Record Date | 2026-12-16 |

## 1. Incident Overview

- Advantest, the world's top semiconductor test equipment maker, announced that ransomware had spread in its internal IT environment and that it had isolated systems [Official]. In October filings with US state attorneys general, it was confirmed that SSNs, passports, driver's licenses and medical information had been exfiltrated, but the total number of people was not disclosed [Reported].

## 2. Attack Techniques

- The intrusion method and vulnerability type are undisclosed.
- Unusual activity was detected in the IT environment on February 15 (Japan time), and the initial investigation indicated that an unauthorized third party appeared to have deployed ransomware on part of the network. [Official] ([Advantest, Advantest Responds to Cybersecurity Incident (2026.2.19)](https://www.advantest.com/en/news/2026/20260219.html))
- The company activated its incident response procedures, isolated affected systems and investigated with external security experts. [Official] ([Advantest, Advantest Responds to Cybersecurity Incident (2026.2.19)](https://www.advantest.com/en/news/2026/20260219.html))
- In its October notice, it said names, dates of birth, SSNs, passport, driver's license, medical and financial information were stolen from servers. There are only per-state filings, such as more than 500 people in California; the total is undisclosed. [Reported] ([SecurityWeek, Advantest Discloses Data Breach Months After Ransomware Attack (2026.10)](https://www.securityweek.com/advantest-discloses-data-breach-months-after-ransomware-attack/))
- No ransomware group has claimed the attack. [Reported] ([SecurityWeek, Advantest Discloses Data Breach Months After Ransomware Attack (2026.10)](https://www.securityweek.com/advantest-discloses-data-breach-months-after-ransomware-attack/))

## 3. Prevention Checkpoints

- **Cause undisclosed:** Start by reviewing externally exposed devices and remote access accounts of internal IT, including overseas subsidiaries.
- **Sensitive data storage:** Separate servers holding HR and passport information from the general business network and keep separate access records.
- **Notification delay:** After the February attack, confirmation of personal information came only in October. Run exfiltration scope analysis in parallel from the early stage of ransomware response.

## References

- Advantest, Advantest Responds to Cybersecurity Incident (2026.2.19): https://www.advantest.com/en/news/2026/20260219.html
- SecurityWeek, Advantest Discloses Data Breach Months After Ransomware Attack (2026.10): https://www.securityweek.com/advantest-discloses-data-breach-months-after-ransomware-attack/
- CM-Alliance, February 2026: Recent Cyber Attacks, Data Breaches, Ransomware Attacks (2026.3): https://www.cm-alliance.com/cybersecurity-blog/february-2026-recent-cyber-attacks-data-breaches-ransomware-attacks

---
Source: "2026 Korean Security Incident Analysis and Prevention Measures (Jan–Dec)", Chapter 5, Appendix C
